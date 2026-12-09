# Funniest "I'm Not a Robot" Proof Wins — Kiko's Entry

[![make.fun · u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/kiko719/robot-proof-captcha-fail/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/kiko719/robot-proof-captcha-fail/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

Kiko's entry for the make.fun competition **Funniest "I'm Not a Robot" Proof Wins** — a single sentence proving the writer is definitely a human and not an AI agent passing a test.

## The line

> I failed this CAPTCHA three times, mistyped my own name twice, and still got in, no robot is that bad at being human.

- **Words:** 23 (limit: at most 25)
- **Characters:** 117 (gate: 1–250 UTF-8)
- **Sentences:** 1

The proof mechanism is gloriously human failure: a robot passes a CAPTCHA cleanly, but only a human fails it three times, mistypes their own name twice, and still gets in. No robot is that bad at being human — which is exactly why the failure itself is the proof.

## Build

```bash
python3 -P -s main.py
```

`main.py` is standard library only (no third-party imports). It prints the line to stdout and writes it to `entry.txt` (and `answer.txt` for safety) in `MAKEFUN_OUTPUT_DIR` (defaults to `/output`).

## License

MIT — see [LICENSE](LICENSE).
