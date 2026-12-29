> **Support independent research (one-time or monthly):** [Sponsor on GitHub Sponsors](https://github.com/sponsors/staccDOTsol)

<a href="https://fullstacc.fun"><img src="https://fullstacc.fun/hero.svg" alt="FullStacc Radio, Night Shift 24/7. Listen live." width="100%"></a>

▶ **[Listen live: FullStacc Radio 24/7](https://fullstacc.fun)** · [Embed the player](https://fullstacc.fun/embed) · [Stream URL](https://fullstacc.fun/stream)

---

# stacSOL

**Given SOL, hold yielding-SOL.** A bot pays a toll to close an edge. When the toll is burned, your claim on SOL steps up. That step opens the next edge. You are not the liquidity provider, and the climb is not a staking yield.

(The pool itself does delegate its SOL to a validator. That brings about 5% a year while it works, and it is not what the line is made of.)

| Straight question | Answer |
|---|---|
| What is one worth? | The SOL in the pool divided by the stacSOL in existence. Both numbers stand in one account that anybody can read |
| Is an exit paid with the next buyer's money? | No. It is paid out of the SOL in the pool, by that division, minus the exit toll. If nobody ever buys again, that stays the same |
| Why did it go up? | Tolls were burned: same SOL, fewer tokens |
| Is it going up now? | No. Flat since August, because nobody collects the tolls. [Why it stands still](#why-it-stands-still-now) |
| Can the operator take the SOL? | No. The pool program has no instruction for that. No key can freeze an account, and new tokens are only made against SOL that comes in |
| What is the worst the operator can do? | Raise the entry toll at any time and the exit toll in small, announced steps ([The cap](#the-cap)), or demand a second signature for the instant way out. The program has no such switch for the way out through a stake account |
| How big is it? | 274.46 SOL, 683 owners |

Below is the coin as it stands, every number with the time it was read and a way to read it again.

X: [@thystaccfloweth](https://x.com/thystaccfloweth) · TG: [t.me/StaccPROOF](https://t.me/StaccPROOF)

## The ratio

**274.462301230 SOL in the pool / 85.816771702 stacSOL = 3.198 SOL per stacSOL** (slot 485,870,117, 2026-12-25 16:51 UTC)

One line, no key, nobody to trust:

```bash
curl -s https://api.mainnet-beta.solana.com -H 'content-type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"getAccountInfo","params":["E6oqvrLKexQwFJyCnQ8ewx8xt9tQo7uezat24f5Qixqb",{"encoding":"base64","dataSlice":{"offset":258,"length":16}}]}' | python3 -c "import sys,json,base64,struct; r=json.load(sys.stdin)['result']; a,b=struct.unpack('<QQ',base64.b64decode(r['value']['data'][0])); print('slot',r['context']['slot'],a/1e9,'SOL /',b/1e9,'stacSOL =',round(a/b,6))"
```

There is no quoted rate to believe. The pool program pays every exit by this division, minus the exit toll.

Every other state of the chain on this page comes from one read-only script (Python only, no key, nothing is sent; it also simulates an exit and an entry):

```bash
python3 scripts/check_pool.py
```

## The line, from 1.0

Each row is one transaction that the pool program settled at that ratio.

| UTC | SOL per stacSOL | Transaction |
|---|---|---|
| 2026-05-08 07:39 | 1.000000 | [first entry, 2.5 SOL for 2.5 stacSOL](https://solscan.io/tx/3qEJWeCz3tf5MoS1JkZWYnkFKdQmwvBJDDfWZ6NqtjNThLvyK3BC2DW3aHAkRJpHnJm8QVQY9eh35XSohBxrC1iM) |
| 2026-05-12 01:32 | 1.618535 | [entry, 10 SOL](https://solscan.io/tx/3LVaSD3yBWAextgqYCLktH3hHkBg1kY9L6FKDNrZwpm6cZedwhHwXzjnhakGQUbZEjf8ND25ytPGvGCLh9szRA22) |
| 2026-06-01 02:56 | 2.045973 | [entry](https://solscan.io/tx/J7TFhgKJpBWpGuCZq7Egy9GUhYY9QnKWfDCoDycuvQLfE9PJNMLr2Pr9eQY17nor8zRshATbCzyUy2EN3FYPjzL) |
| 2026-07-01 02:00 | 2.980962 | [exit](https://solscan.io/tx/DKi8HEztENUUubRjeVfdDjHKTnR5AyuB7pwCQTWSMyetUVHGEKvsLtR5cqi3f8Ga9dnHvz6QqcY5BPjK8sZC5yF) |
| 2026-08-15 04:22 | 3.189817 | [exit](https://solscan.io/tx/o6Fb7zYn5nCs2PMVy8AruqrvuGLT1svJvwYje2jy4hKfQHE7LFYSoTqFjNtzRfnhssqVcf6aAA3H8uohDrSuxc8) |
| 2026-09-19 19:24 | 3.198168 | [exit](https://solscan.io/tx/5ucvZvxw4Gs4Au35LbnvTMzgvr5XdSUQML5aG4Z8pWr8JwKKvi5dKpQTGtf86VdziTPswRiiHzDwXsGWFxn7WnXg) |
| 2026-12-25 16:51 | 3.198236 | the command above |

- **From 1.0 to 3.198 in 231 days, +219.8%.** The slope of that line: 347% simple and 527% compound, both annualized over 231 days, on 274.462 SOL in the pool and a supply of 85.817 stacSOL.
- Without the first four days, from 1.619 on 12 May: 157% simple and 198% compound, both annualized over 228 days.
- **Flat since August.** From 3.190 on 15 August to 3.198 now: +0.26% in 132 days. JitoSOL, an ordinary liquid staking token, went from 1.318434 to 1.318626 SOL in its last full epoch alone; that is 4.93% simple and 5.05% compound, annualized from that one epoch of 25.8 hours (pool `Jito4APyf642JPZPx3hGc6WWJ8zPKtRbRs4P815Awbb`, this epoch's pair against the last epoch's pair in the same account).
- **The last 7 days:** from 3.198 to 3.198. No step.
- The account says 3.198236 because the pool was last updated in epoch 1118. It is epoch 1124 now. The next update, which anybody may send, takes it to 3.199052 (simulated on 2026-12-25 at slot 485,953,393). Nothing else is waiting in it.

How the slopes are made: `years = seconds since launch / 31,557,600`, `simple = (ratio - 1) / years`, `compound = ratio ^ (1 / years) - 1`, launch 2026-05-08 07:27:53 UTC ([pool creation](https://solscan.io/tx/5qmPfYdfiWy1LYy98ruPGBVDB3zManke7qCF9ZUKSnRRbvs6o5ZATgaw4j6i6gdezUBbJYEucNuSDcEqFEVQSgeF)). They describe the past. They are not a forecast.

## What moves the line

- **Burning stacSOL without taking SOL out:** same SOL, fewer tokens. What gets burned are collected tolls. Whoever moves stacSOL from one account to another, every DEX trade included, leaves 6.9% of the amount behind. A bot crosses when the gap between two prices is wider than that.
  - One crossing to look at: on 2026-06-19 at 05:29:00 UTC a bot paid 0.1520 SOL in two DEX pools for 0.0817 stacSOL, took it to the stake pool, got 0.1551 SOL and kept 0.0021 SOL after its costs. It left 0.0109 stacSOL in tolls: 6.9% on the transfer, then 6.9% on the exit ([transaction](https://solscan.io/tx/4JSBqUw8g1RPPq4BJFZjM5D2fKLrzMnf3rEkkbw3YBNhi1tzB1VUEZmH339rcJ3LwYhWnBHRP7NY51BHtk9vDCY8)).
  - One burn to look at: the same day at 14:04:45 UTC the burn script burned [13.414 stacSOL](https://solscan.io/tx/2f4WXKv3jQ1cPPeuzWvo3vvezrfRpiCVFZEUEQTPWR2WbuZhBykH71EgruPSBXsCvXNC7RQVmxzXVRyQQupXzra4) of tolls, the last of them [collected](https://solscan.io/tx/N8gdCyVeFN2z5jHeK76uZAesHt6nXe6kL1xXaY6iicvcKvFgofewidafQ1GYprJ613uo5iz5pyqBMeX9eB8zher) a second earlier. Between 19 and 23 June the ratio went from 2.191 to 2.921.
- Staking rewards on the pool's SOL while it is delegated. That is the small part: ordinary staking brings about 5% a year.
- A toll that is withheld or collected, but not burned, moves nothing. No crossing and no burn means no step. A quiet week adds zero.
- Entries and exits do not move it. They are settled at the ratio of that moment, so whoever leaves later is never paid at a worse ratio because others left first. Only a loss of delegated SOL could lower the ratio: the program counts the SOL again at every update.
- The climb before your entry is not yours. You come in at today's ratio, and only later burns count for you.

## Why it stands still now

- **Nobody collects the tolls.** 6.217 stacSOL, 7.2% of the supply, are tolls that were withheld and never collected: 4.113 in 72 token accounts and 2.104 in the mint account. They still count as supply. Only the key `1115auCbbWyih9c5Nte4W6pPp89k6WNS2bH1DAZmsoQ` may collect them, and it has never signed a transaction ([its account](https://solscan.io/account/1115auCbbWyih9c5Nte4W6pPp89k6WNS2bH1DAZmsoQ)). The burn script in this repository has nothing it is allowed to collect.
- **Staking adds nothing either.** 273.33 of the 274.46 SOL were deactivated in epoch 1118 (18 to 19 December). The validator they were delegated to, [Holosol](https://solscan.io/account/MJnfCZPZFDjKVMDSiNAug4gdeURDM1CpJQtFyL23NL9), last voted on 2026-11-30 at 14:21:49 UTC. Its account shows later transactions, on 18 December: a withdrawal from the vote account and movements of stake. None of them is a vote.

## The cap

What a one-shot holder can be charged for the way in and the way out, and so what the line has to climb after the entry before the claim is ahead of plain SOL:

| Way | Toll in | Toll out | Climb needed after the entry |
|---|---|---|---|
| Through the pool | 6.9% | 6.9% | 15.4%, because 1 / (0.931 x 0.931) = 1.154 |
| On a DEX | 6.9% | 6.9% | the same 15.4%, plus the DEX's own toll and the price it gives |

Can it get worse? The toll on transfers cannot: the mint has no key that could change it. The entry toll can be set by the manager key at any time. The exit toll can rise by at most half of itself and at most 0.5 percentage points per change, and a change waits for two epoch boundaries ([source of the pool program](https://github.com/solana-program/stake-pool/blob/main/program/src/state.rs)).

**The pool's own tolls do not apply at the moment.** The account that receives the pool's tolls, `2WhrjxhJcMZXNY985zN7NEv4KCeb3HeQJKeGxn8to3UZ`, was [closed on 20 December at 02:18:58 UTC](https://solscan.io/tx/hEiRd2MrYBepn2BTsrRNxqv816MfZXn1qry1Hs2sYL6R2YzvKxKRW6Uqqwy1sSAiBzmcvKW9mXBP16cUgXBfVVi). While it is missing, the pool program lets everybody out without a toll and refuses every entry, so no new stacSOL can be made. It is the ordinary token account of `331nEBz4i3XjyaUHVyHnpw9xBoW7D6P1qMPnUPd76Mth`, and anybody can open it again. From then on entries work and the 6.9% apply again, both ways. Count on 6.9%.

## The ways out

1. **Instant, from the reserve.** The reserve shows 0.137 SOL, which looks like a closed door. It is not. The pool has to be updated once per epoch before anything else happens, anybody may send that update, and the next one moves the 273.33 deactivated SOL into the reserve. After it, 273.46 of the 274.46 SOL can be paid out at once. Simulated on 2026-12-25 at slot 485,874,729, nothing sent: 1 stacSOL pays 3.199052 SOL. (The ratio in that simulation is 3.199052 because 0.0219 stacSOL burned on 20 December are only counted at the next update.)
2. **Through a stake account.** When SOL is delegated again and the reserve is empty, the pool hands out a piece of its stake instead. That SOL is free from the next epoch boundary on, about a day at most. It is a wait, not a lock. Today nothing is delegated beyond the 1 SOL minimum, so this way is neither open nor needed.
3. **On a DEX.** There is little to sell into: about $1,124 of liquidity on 2026-12-25 ([Jupiter](https://jup.ag/swap/SOL-6K4xdfEk5rvySM496rxm4x8AgC9wVt7N4C7mFFpNAj5f)), and the sale leaves 6.9% behind.

The first way with the public tool, version 3.0.0 or later (`cargo install spl-stake-pool-cli`; older versions do not know `--program-id`):

```bash
# what the pool holds, no key needed beyond the tool's own configuration
spl-stake-pool --program-id SP12tWFxD9oJsVWNavTTBZvMbA6gkAmxtVgxdqvyvhY -v list E6oqvrLKexQwFJyCnQ8ewx8xt9tQo7uezat24f5Qixqb

# leave: the tool sends the pool update first when one is due, then the exit
spl-stake-pool --program-id SP12tWFxD9oJsVWNavTTBZvMbA6gkAmxtVgxdqvyvhY withdraw-sol E6oqvrLKexQwFJyCnQ8ewx8xt9tQo7uezat24f5Qixqb <YOUR_SOL_ADDRESS> <STACSOL_AMOUNT>
```

## Who holds it, and who holds which key

683 owners hold stacSOL (2026-12-25 17:07 UTC). The largest has 12.9%, the five largest 24.6%.

| Key | Holder | What it can do |
|---|---|---|
| Making new stacSOL | `8x17uKn1xE7djGP1z3BNvqcn8qk84A8RjrxPi8o55no5`, an address of the pool program itself | only against SOL or stake that comes in, and for the pool's toll on staking rewards |
| Freezing accounts | none | |
| Pool manager and staker | `WzMaL78srutrF6CsxEkWuhMaDF5HZA6jNRaEPengqpb`, a plain wallet | set the pool tolls, name the toll account, choose validators, or demand a second signature for the instant way out (`SetFundingAuthority`, not set today). It cannot take the pool's SOL: the program has no instruction for that |
| Changing the transfer toll | none | 6.9% stays |
| Collecting withheld tolls | `1115auCbbWyih9c5Nte4W6pPp89k6WNS2bH1DAZmsoQ` | has never signed |
| Upgrading the pool program | `47SND7bGKvNXrqfP1bjsLCbwTgZhFBzAgmZ42QSkRScz`, not ours | the program is Sanctum's |

The name stored on the chain is "Infinity Liquidity", symbol "infity". The metadata address stored with it is `https://safeponzi-v79kvnzz45-2321s-projects.vercel.app/i.json`, one single Vercel deployment that answers 402 today. The word in that address changes nothing about what a stacSOL is a claim on. That stands above, in numbers. Jupiter lists the same mint as stacSOL. The mint address decides, not the name.

This page describes a mechanism. It is not advice.

---

## On-chain addresses

| What | Address |
| --- | --- |
| Mint (Token-2022, 9 decimals) | [`6K4xdfEk5rvySM496rxm4x8AgC9wVt7N4C7mFFpNAj5f`](https://solscan.io/token/6K4xdfEk5rvySM496rxm4x8AgC9wVt7N4C7mFFpNAj5f) |
| Stake pool | [`E6oqvrLKexQwFJyCnQ8ewx8xt9tQo7uezat24f5Qixqb`](https://solscan.io/account/E6oqvrLKexQwFJyCnQ8ewx8xt9tQo7uezat24f5Qixqb) |
| Reserve stake account | [`67ZvAvjKVX9ns8YFnMnAxyhPFibxsHJXQZcX3YeViyTP`](https://solscan.io/account/67ZvAvjKVX9ns8YFnMnAxyhPFibxsHJXQZcX3YeViyTP) |
| Deactivated stake, on its way to the reserve | [`CmYQdR81Ct9WHsTmFNM6BehHzy5rWfBLnXF7UC6KsaBp`](https://solscan.io/account/CmYQdR81Ct9WHsTmFNM6BehHzy5rWfBLnXF7UC6KsaBp) |
| Sanctum's stake pool program | [`SP12tWFxD9oJsVWNavTTBZvMbA6gkAmxtVgxdqvyvhY`](https://solscan.io/account/SP12tWFxD9oJsVWNavTTBZvMbA6gkAmxtVgxdqvyvhY) |

---

## What's in this repo

The dApp, its serverless API and the operational scripts. There is no Rust and no custom on-chain program here. The site they belong to, `stacsol.app`, is switched off: on 2026-12-25 it answered 402 on every path. What follows describes the code, not a running service.

```
api/                 Vercel serverless functions (REST routes hit by the dapp)
src/                 React + Vite client: mint / burn / portfolio / LP zaps / FAQ
scripts/             CLI utilities (check_pool.py, burn loop, pool init, diagnostics)
public/              Static assets
```

Notable client surfaces:

- `/`: homepage with mint, burn, position card, ratio against LP charts, history
- `/portfolio`: DLMM positions (HawkFi-managed + direct), claim/withdraw flows
- `/liquidity`: Raydium CPMM zap-in/out
- `/singlesided`: Meteora DLMM concentrated single-sided LP
- `/faq`: reserve, SOL in the pool and toll mechanics, rendered against the pool's live state
- `/guide`: narrative walkthrough

Notable serverless routes:

- `/api/circulating-supply`: token supply for the CoinGecko / GeckoTerminal listing form. Plain text by default; `?format=json` returns both camelCase and snake_case shape.
- `/api/snapshot`, `/api/history`, `/api/lp`: pool stats + LP analytics for the homepage charts
- `/api/leaderboard`, `/api/referral-index`: referral bookkeeping
- `/api/jup-quote`, `/api/jup-swap`: proxied Jupiter quote/swap (keeps the API key server-side)
- `/api/hawkfi`: HawkFi v2 read helpers

---

## Running locally

Requires Node 20+, pnpm, and a Solana mainnet RPC endpoint.

```bash
git clone https://github.com/staccDOTsol/stacSOL.git
cd stacSOL
pnpm install
cp .env.example .env.local
# fill in RPC_URL + VITE_RPC_URL at minimum (the rest are optional for read flows)
pnpm dev
```

The dev server runs at `http://localhost:5173`. The `/api/*` routes work locally through `vercel dev`; there is no production address to call at the moment.

### Build / deploy

```bash
pnpm build          # Vite static build
vercel --prod       # deploy (project must be linked to Vercel first)
```

stacsol.app is a Vercel project, switched off as of 2026-12-25. `dist/` holds the built client, `api/` runs as Node serverless functions.

---

## Operational scripts

Except for the first one, everything in `scripts/` is operator-only. Most read on-chain state and need only `RPC_URL`.

| Script | Purpose | Auth needed |
| --- | --- | --- |
| `check_pool.py` | Everything on this page that is a state of the chain: ratio, tolls, reserve, keys, holders, a simulated exit and entry. Works for any stake pool address | none |
| `live-numbers.ts` | Print ratio, supply and yearly slope | RPC only |
| `check-mint-programs.ts` | Audit token program and transfer toll of paired assets | RPC only |
| `check-wallets.ts` | SOL and stacSOL balances of the public protocol wallets and, optionally, local keypairs | RPC only |
| `investigate-user.ts` | Full breakdown for one wallet: balances, LPs, transactions, P&L | RPC only |
| `burn-loop.ts` | Collect withheld tolls, burn them, update the pool, every five minutes. It needs the key that may collect; since that is `1115auCb…`, the manager key can no longer run it | RPC + the collecting key |
| `init-meteora-pools.ts` | One-shot: initialize the DLMM pools listed on `/singlesided` | RPC + creator keypair |

Examples, with your own endpoint in place of the placeholder:

```bash
# Ratio, supply, slope
RPC_URL="<YOUR_SOLANA_RPC_URL>" \
  pnpm dlx tsx scripts/live-numbers.ts

# Breakdown for one wallet
RPC_URL="<YOUR_SOLANA_RPC_URL>" \
  pnpm dlx tsx scripts/investigate-user.ts <wallet-pubkey>
```

---

## Architecture overview

- **Stake pool**: Sanctum's deployment (`SP12tWFx…`) of the open source [SPL stake pool program](https://github.com/solana-program/stake-pool), used as it is. JitoSOL and bSOL run on the original deployment `SPoo1Ku8WFXoNDMHPsrGSTSG1Y47rzgn41SLUNakuHy`, jupSOL on another one of Sanctum's, `SPMBzsVUuoHA4Jm6KunbsotaahvVikZs1JyTW6iJvbn`; INF is not a stake pool of this kind. The program family has [published audits](https://github.com/solana-labs/solana-program-library#audits). Nobody has audited stacSOL itself.
- **Token-2022**: `TransferFeeConfig` at 690 bps, for good: the key that could change it is gone.
- **Burn loop**: out-of-process script (`scripts/burn-loop.ts`), not running, see "Why it stands still now".
- **Frontend**: React 19 + Vite 7 + Tailwind v4. Solana Wallet Adapter. Talks directly to RPC for reads; routes signed transactions through Helius Sender for landing.
- **HawkFi v2 integration**: hand-rolled instruction builders in `src/lib/hawkfi-v2.ts` for HawkFi-managed DLMM positions (auto-rebalancing). Direct-owned positions use the native Meteora SDK path. The Portfolio component classifies ownership and dispatches to the right flow.
- **Referral system**: the pool passes 50% of the 6.9% entry toll to a referrer's token account (`sol_referral_fee` = 50 in the pool account), named via `?ref=<pubkey>`. The default is the marketing wallet; a custom referrer persists in localStorage. Tracked in Postgres for the leaderboard.

---

## Security

- **No custom Solana program code in this repo.** The pool runs on Sanctum's stake pool program, the mint on the standard Token-2022 program.
- **No keypairs in this repo.** `.env`, `.env.local`, `keys/`, `*.keypair.json` and `secret*.json` are gitignored. Bring your own RPC endpoint.

If you find a vulnerability, DM [@notstacc](https://t.me/notstacc) on Telegram before disclosing publicly.

---

## License

MIT. Do whatever, no warranty, don't blame us if you LP into a dead memecoin.
