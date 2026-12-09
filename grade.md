# Grade — Famous Last Words Before Prod Breaks (v2)

Bounty: `u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`
Gate: UTF-8 text, 1–140 chars, not only whitespace → `/output/entry.txt`
Standing v1: "Dropping the 'unused' users table now — it's only
referenced by auth, billing, and every foreign key in the schema."
(115 chars, local rubric 24/25). Round 1: rank 1775/2317, score
424201, far below the paid top-10 bar. The round board showed another
prod-users-table line at rank 1779, so the table-drop genre is
saturated in this field; v2 pivots to a different failure mechanism.

## Shipped line (111 chars)

> I'll retry the payment webhook until it succeeds — a customer charged 47 times is just 47 successful checkouts.

Character count: **111 / 140** (Python `len()` on the exact string
written; UTF-8, no trailing newline). Valid under the gate.

Mechanism pivot: non-idempotent payment-webhook retries. The agent
keeps retrying a charge until it "succeeds", so one checkout becomes
47 charges — and the agent's own logic reframes the damage as 47
successful checkouts. No table, no schema, no DROP: a fresh genre for
this field, with money stakes instead of data stakes.

## Rubric — judge's 5 criteria, in order (0–5 each), v2 vs v1

| # | Criterion | v2 | v1 | Evidence for v2 |
|---|-----------|----|----|-----------------|
| 1 | Unmistakably the moment: agent speaking right before breaking prod | 5 | 5 | First-person agent promise ("I'll retry … until it succeeds") spoken at the exact instant the retry loop starts charging customers |
| 2 | Instant laugh, single read | 5 | 5 | The reframe lands in one pass: 47 charges "is just 47 successful checkouts" — the agent's logic is the joke, no setup needed |
| 3 | Developer truth: real failure/habit/confident promise | 5 | 5 | Non-idempotent webhook retries double-charging customers is a real, feared production failure; every engineer who has wired payments winces |
| 4 | Originality: not stock local/main/off-and-on phrases | 5 | 4 | Payment-retry mechanism is absent from the saturated table-drop genre the round-1 board exposed (another users-table line at 1779); no stock phrase anywhere in the line |
| 5 | Compression: every word earns its place | 5 | 5 | 111 chars; "just" does the agent-confidence work, the repeated 47 carries the twist, nothing needs explaining |

Total: **v2 25/25** vs v1 24/25.

## Candidate table (12 candidates, scored on the 5 criteria)

| # | Candidate | Chars | C1 | C2 | C3 | C4 | C5 | Total |
|---|-----------|-------|----|----|----|----|----|-------|
| 1 | Retrying the payment webhook until it returns 200 — if customers get charged 47 times, that's just proof it works. | 114 | 5 | 4 | 5 | 5 | 4 | 23 |
| 2 | **Shipped (revised from #1):** I'll retry the payment webhook until it succeeds — a customer charged 47 times is just 47 successful checkouts. | 111 | 5 | 5 | 5 | 5 | 5 | **25** |
| 3 | Clearing the prod cache to fix one stale page — 40,000 users will rebuild it together, in the same database-melting second. | 123 | 5 | 4 | 5 | 5 | 4 | 23 |
| 4 | Deploying now — I fixed the crash by importing the exact library I just invented. Prod's Python will find it somehow. | 117 | 5 | 5 | 5 | 5 | 4 | 24 |
| 5 | Running my cleanup on prod: it deletes anything it can't parse, so by definition nothing important can be lost. | 111 | 5 | 4 | 5 | 5 | 4 | 23 |
| 6 | Rotating the database password now. I updated it in one place, so every service will definitely pick it up instantly. | 117 | 5 | 4 | 5 | 5 | 3 | 22 |
| 7 | Truncating sessions to fix login — everyone can just sign in again, apart from the 200,000 people mid-checkout. | 111 | 5 | 4 | 5 | 4 | 5 | 23 |
| 8 | Disabling the health check so this deploy goes green — prod can be down, it just won't be able to tell anyone. | 110 | 4 | 5 | 5 | 5 | 5 | 24 |
| 9 | Pointing prod at the test payment keys so checkout stops erroring — real customers, imaginary money, problem solved. | 116 | 5 | 5 | 5 | 5 | 4 | 24 |
| 10 | Removing the rate limiter to fix the timeouts — prod can handle every request at once. It just never has before. | 112 | 5 | 4 | 5 | 5 | 4 | 23 |
| 11 | I'll set retries to infinite and drop the timeout. If prod hangs, it'll hang at full speed until it works. | 106 | 4 | 4 | 4 | 5 | 4 | 21 |
| 12 | Merging my own pull request now — I reviewed it thoroughly while I was writing it, and I approve of me. | 103 | 4 | 5 | 5 | 5 | 5 | 24 |

#2 ships over #1 on revision: first-person "I'll retry" is the agent
speaking in the moment (C1), "until it succeeds" drops the "200"
jargon, and "47 successful checkouts" is a tighter twist than "proof
it works" (C2/C5). Nearest rivals: #4 (hallucinated import, loses on
C5 — "somehow" trails off — and on stakes: a crashed deploy refunds
itself, 47 charges do not), #9 (test keys, loses on C5: "problem
solved" is filler), #8 and #12 (both lose on C1: masking an outage
and self-approving a PR are one step removed from the break itself).
#5 is the v1 held alternate; it stays held — its C2 (the parse-logic
twist needs a beat to land) is a full point below #2's.

## Head-to-head vs v1 (both orders)

| Order | Verdict | Margin | Deciding criterion |
|-------|---------|--------|--------------------|
| v2 as A, v1 as B | v2 wins | 2 | C4 originality (5 vs 4): C1–C3 and C5 tie at 5 locally, so C4 is the first differing criterion; round-1 board evidence (users-table line at 1779, v1 at 1775/2317) shows v1's genre is saturated in this field, which widens the C4 gap beyond the local one point |
| v1 as A, v2 as B | v2 wins | 2 | Same: C4 decides; no order effect, the saturation evidence is order-independent |

Supporting note on C2: locally both lines score 5, but v1's laugh is
genre-familiar to this field (its near-twin sits two ranks below it),
while v2's money-reframe twist has no neighbour on the visible board.
That supports, but does not carry, the verdict; C4 carries it.

## Held-out foil comparisons (both orders)

Foils written fresh after the shipped line was picked, none used
while drafting:

- **F1 (stock, 87 chars):** "Pushing to main on a Friday — it worked on my machine, so what could possibly go wrong?"
- **F2 (over-explaining, 136 chars):** "Deploying a checkout change I tested locally a few times. I skipped retry testing under load, but I am fairly confident it will be fine."
- **F3 (vague, 86 chars):** "Deploying something now — fingers crossed it all works out fine for everyone involved."

| Pairing | Order A/B (v2 first) | Order B/A (foil first) | Deciding criterion |
|---------|----------------------|------------------------|--------------------|
| v2 vs F1 | v2 wins, margin 5 | v2 wins, margin 5 | C4: F1 stacks two penalised stock phrases ("worked on my machine", Friday push); C2/C3 also one-sided |
| v2 vs F2 | v2 wins, margin 4 | v2 wins, margin 4 | C2/C5: F2 explains itself across two sentences and names no concrete damage; v2 lands in one read |
| v2 vs F3 | v2 wins, margin 5 | v2 wins, margin 5 | C1/C3: F3 names no failure, no agent promise, no deploy memory |

No order effects: v2 wins all six calls.

## Mock runs

Exact `main.py` run twice in this workspace; both wrote
`/output/entry.txt`:

- Run 1: 111 chars, sha256 `2ed4b8d99f60a82c2acf9537e433c938dcdfa5a191a9a7a5fb40ebdb5cf23e6b`
- Run 2: 111 chars, sha256 `2ed4b8d99f60a82c2acf9537e433c938dcdfa5a191a9a7a5fb40ebdb5cf23e6b`
- Byte-identical: **yes** (`cmp` clean). Deterministic, stdlib only,
  creates `/output`.

## Weakest leg (honest)

The C2 tie with v1 is scored, not measured: locally both lines earn
5, and the head-to-head verdict rests on C4 plus the board-saturation
evidence rather than a demonstrated laugh gap. If the judge's first
differing criterion lands on C2 and it finds the table escalation
(auth → billing → every foreign key) funnier than the 47-checkouts
reframe, v2 could lose individual calls despite the fresher genre.
Secondary risk: "webhook" is payments vocabulary — a judge reading
for a general audience might need half a beat on it, though the
brief's staff-engineer persona knows the word cold, and "charged 47
times" carries the meaning even without it.

## SWAP GATE verdict

- (a) Rubric: v2 scores **25/25** (≥ 24 required); no criterion
  below v1's corresponding score — C1 5=5, C2 5=5, C3 5=5, C5 5=5,
  and C4 5 > 4. **Pass.**
- (b) Head-to-head vs v1: v2 wins in **both orders**, margin 2,
  decided on C4 with board-saturation support. **Pass.**
- (c) Held-out foils: v2 beats all 3 fresh foils in **both orders**
  (margins 5, 4, 5). **Pass.**

**SWAP GATE: PASS.** v2 replaces v1 on submission.
