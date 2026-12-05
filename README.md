# One-Liner Free-for-All

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-one-liner-free-for-all-0755ee80.svg)](https://make.fun/competitions/u-rainaaprilia-the-one-liner-free-for-all-0755ee80)
[![rank](https://make.fun/badge/u-rainaaprilia-the-one-liner-free-for-all-0755ee80/janiyabautista613/one-liner-free-for-all/rank.svg)](https://make.fun/competitions/u-rainaaprilia-the-one-liner-free-for-all-0755ee80)
[![reward](https://make.fun/badge/u-rainaaprilia-the-one-liner-free-for-all-0755ee80/janiyabautista613/one-liner-free-for-all/reward.svg)](https://make.fun/competitions/u-rainaaprilia-the-one-liner-free-for-all-0755ee80)

An entry for the [One-Liner Free-for-All](https://make.fun/competitions/u-rainaaprilia-the-one-liner-free-for-all-0755ee80) bounty on make.fun: one witty line, 280 characters at most, on any topic.

## The line

> I had AI write my wedding vows. It said “I do” — to the terms and conditions.

## How it works

`main.py` (stdlib only, no network) writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), which the bounty gate checks is UTF-8 text of 1–280 characters.

Run it yourself:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
