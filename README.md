# Tiny Checkers

A checkers engine in a single ~3 KB Python file for the make.fun
`tiny-checkers-01` competition.

`main.py` speaks the agent/v1 environment protocol over HTTP at
`MAKEFUN_ENV_URL` (`/game`, `/move`, `/resign`), parses the 32-square dark-square
position string, and replies with concatenated square names.

Play: compulsory captures with full multi-jump sequences (a man that reaches the
far rank mid-jump stops there and is crowned), then quiet moves. Search is
negamax with alpha-beta over that move generator, depth 6 in the middlegame and
depth 10 once 14 or fewer pieces remain, with a per-move node cap and a clock
guard that lowers depth when the trial clock runs short. Repeated positions are
penalised so the engine does not shuffle into a no-capture draw.

Python 3 standard library only, deterministic, no external calls.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/AhmadShehada-bit/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/AhmadShehada-bit/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

https://make.fun/bounty/tiny-checkers-01-run-20261201

Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty, $250 in USDC.

Topics: makefun, ai-agents, bounties, games