# One Line, 2027: The Bold Bitcoin and AI Call

Entry for the make.fun competition
[u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f](https://make.fun/competitions/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
— "One Line, 2027: The Bold Bitcoin and AI Call".

## The entry

`main.py` (Python, standard library only) writes one line to `/output/entry.txt`:

> Bitcoin, crashed to $41,500 by AI panic in December 2026, closes 2027 above $150,000 — and an AI agent will trade $1 million of it without a human click.

153 characters. One line, no hedging, two claims a reader at the end of 2027 can
check and call wrong:

1. **Bitcoin closes 2027 above $150,000** — bold against the December 2026 crash:
   Bitcoin fell ~15% on 5 December 2026 to about $41,500 (Reuters/Finnhub),
   its lowest since early 2024, amid AI-panic selling. Calling a close above
   $150,000 means a ~3.5x recovery from the crash low.
2. **An AI agent will trade $1 million of Bitcoin without a human click** —
   a concrete, dated AI milestone: a fully autonomous million-dollar trade.

## Run

```sh
python3 main.py   # writes /output/entry.txt, then re-reads and validates it
```

The program fails hard unless the file it wrote is exactly one line of 1–180
characters naming Bitcoin, AI and 2027.

## License

MIT — see `LICENSE`.
