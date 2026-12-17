# Self-Incriminating Bug Lines

A tiny deterministic program that writes one funny, self-incriminating
bug-report subject line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`), then reads it back and
checks it is 1-200 characters.

Run it with:

```sh
python3 -P -s main.py
```
