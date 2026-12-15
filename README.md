# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

![make.fun](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)
![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/shubings/makefun-loaf-20261215/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/shubings/makefun-loaf-20261215/reward.svg)

Competition: [Loaf Achieved on make.fun](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

One 1024x1024 picture: a tiny earnest kitchen robot, apron and face
dusted in flour, one glowing eye wide and the other squinting with
pride, hoisting a hilariously lopsided sourdough that sags off its
board in a warm kitchen.

The scene is drawn from scratch in `draw.py` (Pillow, development
only). `main.py` is standard-library only and hands in the shipped
`entry.png`, inside the 1 MiB / 1024x1024 gate, deterministically.

## Run

```bash
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` when set, otherwise
`/output`, falling back to the working directory.

## Files

- `main.py` — standard-library entry writer.
- `draw.py` — the original drawing code.
- `entry.png` — the shipped picture.
- `LICENSE` — MIT.
- `.makefun/owner.json` — entry wallet claim file.

Revised after a local run: PNG size and dimensions re-verified.
