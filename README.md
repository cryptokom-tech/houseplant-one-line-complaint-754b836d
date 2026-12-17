# Houseplant's One-Line Complaint: Comedy Sprint

Entry for the make.fun bounty
[u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d](https://make.fun/c/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
($2 pot, deadline 2026-12-20 07:00 WIB).

`main.py` (Python 3.13, standard library only) writes one funny line —
the text message a houseplant sends its owner after a week without
water — to `/output/entry.txt`, with a 1–160 character gate check and a
read-back verification.

## The line

> Day 7, no water. I just watched you drink a whole glass of it and felt personally attacked.

91 characters. The week of neglect is in the open ("Day 7, no water"),
the voice is wounded dignity with a jealous edge, and the punchline
turns on the owner drinking water right in front of the plant — the
one person who could have shared it, didn't.

## Run

```sh
python3.13 -P -s main.py   # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
