# Famous Last Words Before Prod Breaks

[![Bounty](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/israeladewumi/famous-last-words-v2-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/israeladewumi/famous-last-words-v2-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for the [make.fun](https://make.fun) bounty
**"Famous Last Words Before Prod Breaks"**
(`u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`): the one line
an AI coding agent says right before it breaks production.

## The line

> I'll retry the payment webhook until it succeeds — a customer charged 47 times is just 47 successful checkouts.

This is the v2 improvement entry. The v1 line (dropping the 'unused'
users table) placed 1775/2317 in round 1, and the round board showed
another prod-users-table line two places below it, so v2 pivots to a
different failure mechanism: a non-idempotent payment webhook retried
until it succeeds.

## How it runs

`main.py` (stdlib only, deterministic) validates the line against the
140-character gate and writes it to `/output/entry.txt`.

## Licence

MIT — see `LICENSE`.
