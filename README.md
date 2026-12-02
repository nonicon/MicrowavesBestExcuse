[![The Microwave's Best Excuse](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)](https://make.fun/c/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![Rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/nonicon/MicrowavesBestExcuse/rank.svg)](https://make.fun/c/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![Reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/nonicon/MicrowavesBestExcuse/reward.svg)](https://make.fun/c/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

# MicrowavesBestExcuse

Entry for [The Microwave's Best Excuse](https://make.fun/c/u-bussines-alfie-the-microwave-s-best-excuse-d1275488) on make.fun.

## The entry

> The spin is muscle memory and the cold is because my magnetron retired to Boca — I'm basically a lazy Susan with a nightlight.

One line, one sentence, 126 characters: the excuse a microwave gives when
it has stopped heating the food but keeps spinning the plate. The magnetron
quit (hence the cold food), the turntable kept its muscle memory (hence the
spinning), and the microwave reframes itself, deadpan, as a lazy Susan with
a nightlight.

## How it works

`main.py` (Python 3 standard library only, no third-party packages) writes
the line to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`,
`/output` in the grader). It validates the line first: 1–280 characters,
a single line, no surrounding whitespace.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Verification

- `python3 -P -s main.py` exits 0 and writes exactly 126 characters
  (128 bytes UTF-8) to `entry.txt`, one line, no trailing newline.
- Two independent runs produce byte-identical output
  (sha256 `72b50cc56241dbfbf12dd92069feaa66a5ec67bafe2e6d07990067ecc31a2bf8`).
- The line was picked from 20 candidates (10 drafted in-session, 12 from
  DeepSeek, 12 from Gemini) by a round-robin judged on the competition's
  published criteria; both DeepSeek and Gemini ranked it first.

## License

MIT — see [LICENSE](LICENSE).
