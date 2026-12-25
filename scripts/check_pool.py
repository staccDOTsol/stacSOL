#!/usr/bin/env python3
"""Read a stake pool from the chain and say what a holder can check: ratio, tolls, exits, keys, holders.

    python3 check_pool.py [POOL_ADDRESS]

Only the Python standard library. No key, no wallet. Nothing is sent: the exit and the entry are
simulated by the RPC node with an existing holder's address and without a signature.
Another endpoint: RPC_URL=https://... python3 check_pool.py
"""
import base64, hashlib, json, os, struct, sys, time, urllib.error, urllib.request

POOL = sys.argv[1] if len(sys.argv) > 1 else "E6oqvrLKexQwFJyCnQ8ewx8xt9tQo7uezat24f5Qixqb"
URL = os.environ.get("RPC_URL", "https://api.mainnet-beta.solana.com")
SYSTEM, STAKE = "1" * 32, "Stake11111111111111111111111111111111111111"
CLOCK, HISTORY = "SysvarC1ock11111111111111111111111111111111", "SysvarStakeHistory1111111111111111111111111"
TOKEN_2022 = "TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb"
ABC = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
P = 2**255 - 19
D = -121665 * pow(121666, P - 2, P) % P


def rpc(method, *params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    for wait in (1, 3, 11, 11, 11, 0):
        try:
            req = urllib.request.Request(URL, body, {"Content-Type": "application/json", "User-Agent": "check-pool"})
            answer = json.load(urllib.request.urlopen(req, timeout=40))
            if "result" in answer:
                return answer["result"]
            error = answer.get("error")
        except (urllib.error.URLError, OSError, ValueError) as e:
            error = e
        time.sleep(wait)
    sys.exit(f"{method}: {error}")


def enc(raw):
    n, s = int.from_bytes(raw, "big"), ""
    while n:
        n, r = divmod(n, 58)
        s = ABC[r] + s
    return "1" * (len(raw) - len(raw.lstrip(b"\0"))) + s


def dec(text):
    n = 0
    for c in text:
        n = n * 58 + ABC.index(c)
    return n.to_bytes(32, "big")


def pda(program, *seeds):
    """The program's own address for these seeds: the first hash that is not a point of the curve."""
    for bump in range(255, -1, -1):
        h = hashlib.sha256(b"".join(seeds) + bytes([bump]) + dec(program) + b"ProgramDerivedAddress").digest()
        y = int.from_bytes(h, "little") & ((1 << 255) - 1)
        x2 = (y * y - 1) * pow(D * y * y + 1, P - 2, P) % P
        if y >= P or (x2 and pow(x2, (P - 1) // 2, P) != 1):
            return enc(h)


def account(address):
    r = rpc("getAccountInfo", address, {"encoding": "base64", "commitment": "finalized"})
    v = r["value"]
    return (r["context"]["slot"], base64.b64decode(v["data"][0]), v["lamports"], v["owner"]) if v else (r["context"]["slot"], None, 0, None)


class Reader:
    def __init__(self, raw, at=0):
        self.raw, self.at = raw, at

    def take(self, n):
        self.at += n
        return self.raw[self.at - n:self.at]

    def u8(self): return self.take(1)[0]
    def u64(self): return int.from_bytes(self.take(8), "little")
    def key(self): return enc(self.take(32))
    def maybe_key(self): return self.key() if self.u8() else None

    def toll(self):
        whole, part = self.u64(), self.u64()
        return part / whole if whole else 0.0

    def coming_toll(self): return self.toll() if self.u8() else None


def read_pool(raw):
    r, p = Reader(raw, 1), {}
    for name in ("manager", "staker", "stake_deposit_key"):
        p[name] = r.key()
    r.u8()
    for name in ("list", "reserve", "mint", "toll_account", "token_program"):
        p[name] = r.key()
    p["sol"], p["supply"], p["epoch"] = r.u64(), r.u64(), r.u64()
    r.take(48)  # lockup
    p["epoch_toll"], p["epoch_toll_next"] = r.toll(), r.coming_toll()
    r.maybe_key(), r.maybe_key()
    p["stake_entry"], p["stake_exit"], p["stake_exit_next"] = r.toll(), r.toll(), r.coming_toll()
    p["stake_referrer"], p["entry_key"], p["entry"], p["referrer"] = r.u8(), r.maybe_key(), r.toll(), r.u8()
    p["exit_key"], p["exit"], p["exit_next"] = r.maybe_key(), r.toll(), r.coming_toll()
    p["last_supply"], p["last_sol"] = r.u64(), r.u64()
    return p


def extension(raw, kind):
    at = 166
    while at + 4 <= len(raw):
        t, n = struct.unpack_from("<HH", raw, at)
        if t == 0:
            return None
        if t == kind:
            return raw[at + 4:at + 4 + n]
        at += 4 + n


def message(payer, instructions):
    """An unsigned legacy transaction: the node replaces the blockhash and checks no signature."""
    use = {payer: [True, True]}
    for program, accounts, _ in instructions:
        for address, signs, writes in accounts:
            flags = use.setdefault(address, [False, False])
            flags[0] |= signs
            flags[1] |= writes
        use.setdefault(program, [False, False])
    keys = sorted(use, key=lambda a: (a != payer, not use[a][0], not use[a][1]))
    short = lambda n: bytes([n]) if n < 128 else bytes([n & 127 | 128, n >> 7])
    head = bytes([sum(use[a][0] for a in keys), sum(use[a] == [True, False] for a in keys), sum(use[a] == [False, False] for a in keys)])
    out = head + short(len(keys)) + b"".join(map(dec, keys)) + bytes(32) + short(len(instructions))
    for program, accounts, data in instructions:
        out += bytes([keys.index(program)]) + short(len(accounts)) + bytes(keys.index(a) for a, _, _ in accounts) + short(len(data)) + data
    return base64.b64encode(short(head[0]) + bytes(64 * head[0]) + out).decode()


def simulate(payer, instructions, watch):
    r = rpc("simulateTransaction", message(payer, instructions), {
        "encoding": "base64", "sigVerify": False, "replaceRecentBlockhash": True, "commitment": "finalized",
        "accounts": {"encoding": "base64", "addresses": watch}})
    v = r["value"]
    why = next((l.split("Error: ")[-1] for l in reversed(v.get("logs") or []) if "Error: " in l), v["err"]) if v["err"] else None
    return r["context"]["slot"], why, v.get("accounts")


def main():
    slot, raw, _, program = account(POOL)
    p = read_pool(raw)
    now = rpc("getEpochInfo", {"commitment": "finalized"})
    stamp = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(rpc("getBlockTime", slot)))
    ratio = p["sol"] / p["supply"]
    speed = rpc("getRecentPerformanceSamples", 30)
    left = (now["slotsInEpoch"] - now["slotIndex"]) * sum(x["samplePeriodSecs"] for x in speed) / sum(x["numSlots"] for x in speed) / 3600
    print(f"slot {slot:,}, {stamp} UTC, epoch {now['epoch']}, next epoch in about {left:.0f} hours")
    print(f"{p['sol'] / 1e9:.9f} SOL / {p['supply'] / 1e9:.9f} tokens = {ratio:.6f} SOL per token")
    print(f"pool {POOL}, last updated in epoch {p['epoch']}, program {program}")

    authority = pda(program, dec(POOL), b"withdraw")
    validators, pairs, largest = account(p["list"])[1], [], (0, None)
    for i in range(struct.unpack_from("<I", validators, 5)[0]):
        at = 9 + 73 * i
        seed, suffix, vote = struct.unpack_from("<Q", validators, at + 24)[0], validators[at + 36:at + 40], validators[at + 41:at + 73]
        active = pda(program, vote, dec(POOL), *([suffix] if any(suffix) else []))
        moving = pda(program, b"transient", vote, dec(POOL), struct.pack("<Q", seed))
        pairs += [(active, False, True), (moving, False, True)]
        largest = max(largest, (struct.unpack_from("<Q", validators, at)[0], active))
        seen = rpc("getVoteAccounts", {"votePubkey": enc(vote), "keepUnstakedDelinquents": True})
        last = (seen["current"] + seen["delinquent"] + [{}])[0].get("lastVote")
        voting = "voting" if seen["current"] else f"not voting, last vote in slot {last:,} ({time.strftime('%Y-%m-%d %H:%M', time.gmtime(rpc('getBlockTime', last)))} UTC)" if last else "no vote on record"
        print(f"validator {enc(vote)}: {struct.unpack_from('<Q', validators, at)[0] / 1e9:.9f} SOL delegated, {struct.unpack_from('<Q', validators, at + 8)[0] / 1e9:.9f} SOL on the way in or out; {voting}")
    reserve = account(p["reserve"])[2]
    print(f"reserve {p['reserve']}: {reserve / 1e9:.9f} SOL")

    toll_there = account(p["toll_account"])[1] is not None
    show = lambda v: f"{100 * v:.2f}%"
    print(f"tolls on record: entry {show(p['entry'])}, exit {show(p['exit'])}, on staking rewards {show(p['epoch_toll'])}, exit toll already announced: {show(p['exit_next']) if p['exit_next'] is not None else 'none'}")
    print(f"toll account {p['toll_account']}: {'exists' if toll_there else 'does not exist, so the pool charges no exit toll and takes no entry until it exists again'}")
    print(f"manager {p['manager']}, staker {p['staker']}, extra key needed for an instant exit: {p['exit_key'] or 'none'}")

    mint = account(p["mint"])[1]
    key = lambda at: enc(mint[at + 4:at + 36]) if mint[at] else "none"
    print(f"token {p['mint']}: mint key {key(0)}{' (the pool program itself)' if key(0) == authority else ''}, freeze key {key(46)}")
    if p["token_program"] != TOKEN_2022:
        return
    toll = extension(mint, 1)
    if toll:
        name = lambda b: enc(b) if any(b) else "none"
        old, new = struct.unpack_from("<QQH", toll, 72), struct.unpack_from("<QQH", toll, 90)
        live = new if now["epoch"] >= new[0] else old
        print(f"toll on every transfer: {show(live[2] / 1e4)} now" + (f", {show(new[2] / 1e4)} from epoch {new[0]}" if live is not new else "") + f"; key that sets it {name(toll[:32])}, key that collects it {name(toll[32:64])}")
    held = rpc("getProgramAccounts", TOKEN_2022, {"encoding": "base64", "commitment": "finalized", "filters": [{"memcmp": {"offset": 0, "bytes": p["mint"]}}]})
    owners, holders, kept = {}, [], 0
    for x in held:
        b = base64.b64decode(x["account"]["data"][0])
        amount, owner = struct.unpack_from("<Q", b, 64)[0], enc(b[32:64])
        kept += struct.unpack("<Q", extension(b, 2) or bytes(8))[0]
        if amount:
            owners[owner] = owners.get(owner, 0) + amount
            holders.append((amount, owner, x["pubkey"]))
    supply, in_mint = struct.unpack_from("<Q", mint, 36)[0], struct.unpack_from("<Q", toll, 64)[0] if toll else 0
    top = sorted(owners.values(), reverse=True)
    print(f"supply {supply / 1e9:.9f} = in accounts {sum(top) / 1e9:.9f} + tolls withheld in accounts {kept / 1e9:.9f} + tolls withheld in the mint {in_mint / 1e9:.9f}")
    print(f"holders {len(owners)}; the largest has {100 * top[0] / sum(top):.1f}%, the five largest {100 * sum(top[:5]) / sum(top):.1f}%")

    who = None
    for amount, owner, address in sorted(holders, reverse=True):
        if amount < 10**4 or address == p["toll_account"]:
            continue
        info = rpc("getAccountInfo", owner, {"encoding": "base64", "dataSlice": {"offset": 0, "length": 0}})["value"]
        if info and info["owner"] == SYSTEM and info["lamports"] > 2 * 10**6:
            who = (min(amount, 10**9 if reserve > 10**9 else 10**7), owner, address, info["lamports"])
            break
    if not who:
        return
    amount, owner, address, before = who
    update = [
        (program, [(POOL, False, False), (authority, False, False), (p["list"], False, True), (p["reserve"], False, True), (CLOCK, False, False), (HISTORY, False, False), (STAKE, False, False)] + pairs, b"\x06" + bytes(5)),
        (program, [(POOL, False, True), (authority, False, False), (p["list"], False, True), (p["reserve"], False, False), (p["toll_account"], False, True), (p["mint"], False, True), (TOKEN_2022, False, False)], b"\x07")]
    s, why, after = simulate(owner, update, [POOL, p["reserve"]])
    if not why:
        q = read_pool(base64.b64decode(after[0]["data"][0]))
        reserve = after[1]["lamports"]
        amount = min(who[0] if reserve < 5 * 10**9 else 10**9, max(a for a, o, t in holders if t == address))
        print(f"simulated at slot {s:,}, after a pool update that anybody may send: ratio {q['sol'] / q['supply']:.6f}, reserve {reserve / 1e9:.9f} SOL")
    leave = (program, [(POOL, False, True), (authority, False, False), (owner, True, False), (address, False, True), (p["reserve"], False, True), (owner, False, True), (p["toll_account"], False, True), (p["mint"], False, True), (CLOCK, False, False), (HISTORY, False, False), (STAKE, False, False), (TOKEN_2022, False, False)], b"\x10" + struct.pack("<Q", amount))
    s, why, after = simulate(owner, update + [leave], [owner])
    print(f"simulated at slot {s:,}, instant exit of {amount / 1e9} tokens: " + (f"refused, {why}" if why else f"pays {(after[0]['lamports'] - before + 5000) / 1e9:.9f} SOL, {(after[0]['lamports'] - before + 5000) / amount:.6f} per token"))
    # the second way out: a piece of the delegated stake, at least 1 SOL plus rent, free from the next epoch on
    part = int(1.1e9 / ratio)
    enough = next(((o, t) for a, o, t in sorted(holders, reverse=True) if a >= part and t != p["toll_account"] and rpc("getBalance", o)["value"] > 10**7), None) if largest[0] > 3 * 10**9 else None
    if enough:
        holder, purse = enough
        new = pda(program, b"any unused address", dec(holder))
        split = [(SYSTEM, [(holder, True, True), (new, True, True)], struct.pack("<IQQ", 0, 2282880, 200) + dec(STAKE)),
                 (program, [(POOL, False, True), (p["list"], False, True), (authority, False, False), (largest[1], False, True), (new, False, True), (holder, False, False), (holder, True, False), (purse, False, True), (p["toll_account"], False, True), (p["mint"], False, True), (CLOCK, False, False), (TOKEN_2022, False, False), (STAKE, False, False)], b"\x0a" + struct.pack("<Q", part)),
                 (STAKE, [(new, False, True), (CLOCK, False, False), (holder, True, False)], struct.pack("<I", 5))]
        s, why, after = simulate(holder, update + split, [new])
        got = 0 if why else struct.unpack_from("<Q", base64.b64decode(after[0]["data"][0]), 156)[0]
        print(f"simulated at slot {s:,}, exit of {part / 1e9:.9f} tokens through a stake account: " + (f"refused, {why}" if why else f"{got / 1e9:.9f} SOL, {got / part:.6f} per token, free to withdraw from the next epoch on"))
    if before < 1.5 * 10**7:
        return
    enter = (program, [(POOL, False, True), (authority, False, False), (p["reserve"], False, True), (owner, True, True), (address, False, True), (p["toll_account"], False, True), (address, False, True), (p["mint"], False, True), (SYSTEM, False, False), (TOKEN_2022, False, False)], b"\x0e" + struct.pack("<Q", 10**7))
    s, why, _ = simulate(owner, update + [enter], [address])
    print(f"simulated at slot {s:,}, entry with 0.01 SOL: " + (f"refused, {why}" if why else "accepted"))


main()
