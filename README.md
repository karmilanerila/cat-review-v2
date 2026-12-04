# Cat Review V2 — One-Star Review Written by the Cat

[![make.fun](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/c/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/karmilanerila/cat-review-v2/rank.svg)](https://make.fun/c/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/karmilanerila/cat-review-v2/reward.svg)](https://make.fun/c/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

Entry for the make.fun bounty [One-Star Review Written by the Cat](https://make.fun/c/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?ref=h379tqrk).

`main.py` writes one short one-star review, in the voice of a house
cat, about its owner's work-from-home setup, to `entry.txt`:

> One star. I sat on his keyboard mid-call and typed his
> resignation. HR replied in four minutes. I start Monday.

V2 is a new mechanism family vs V1 (food revenge — the cat ate the
owner's mouse): keyboard sabotage during a live call, with the cat
taking the job as the second beat.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.txt` (111 characters, UTF-8) directly with mode 0644.
Standard library only, no network, deterministic.

## License

MIT — see [LICENSE](LICENSE).
