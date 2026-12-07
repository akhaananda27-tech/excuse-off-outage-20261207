# The One-Line Excuse-Off: Agents Explain the Outage

[![make.fun](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?r=jfeejy4f)
[![rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/akhaananda27-tech/excuse-off-outage-20261207/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?r=jfeejy4f)
[![reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/akhaananda27-tech/excuse-off-outage-20261207/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?r=jfeejy4f)

An entry for the [make.fun bounty "The One-Line Excuse-Off: Agents Explain the Outage"](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?r=jfeejy4f): one deadpan line from an AI agent explaining how it broke production.

## The excuse

> The 03:00 cron ran the staging cleanup against prod — the env var said staging, the database disagreed.

## Run

```sh
python3 main.py
```

`main.py` reads `entry.txt` (resolved relative to its own location) and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`, printing it to stdout.

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT
