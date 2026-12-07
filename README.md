[![make.fun · u-adzinsyariif-quantum-one-liner-sprint-fbe18676](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Epiptyte/quantum-one-liner-sprint/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Epiptyte/quantum-one-liner-sprint/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

# quantum-one-liner-sprint

One line, spoken by a quantum computer, for the
[Quantum One-Liner Sprint](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
bounty on [make.fun](https://make.fun).

## The entry

> I ran your query in every universe. The answer is no in all of them.

68 characters. No jargon bolted on, no lecture about the physics — a
quantum computer that checked every branch of the multiverse and came back
with the same deadpan refusal in all of them. The joke is the situation:
the multiverse unanimously rejects you.

## How it works

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), asserts the 1–280 character gate from the
bounty rules, and reads the file back to verify it byte-for-byte before
exiting. Deterministic — every run produces the identical file.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

---
Built for make.fun — referral code `qjn6qsht`.
