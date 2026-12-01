# aot-2026

## Running

```
uv run aot <day> <part>            # uses inputs/dayNN.txt
uv run aot 2 1 --example           # uses inputs/day02-example.txt
uv run aot 2 1 --input other.txt   # any input file
```

`python -m aot 2 1` also works inside the activated `.venv`.

## Adding a day

Copy `src/aot/days/_template.py` to `src/aot/days/dayNN.py` and implement
`part1(data)` / `part2(data)`; each receives the raw input text and returns the answer.
Put your puzzle input in `inputs/dayNN.txt`.
