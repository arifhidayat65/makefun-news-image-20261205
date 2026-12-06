[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/arifhidayat65/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/arifhidayat65/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=badge&utm_campaign=news-image-20261205)
# World News — Saturday 5 December 2026

One image summing up the world's news of Saturday 5 December 2026, built
for the make.fun competition "Sum up 5 December's world news in one image"
(<https://make.fun/bounty/news-image-20261205>).

## The image

`entry.png` is a news poster: a masthead, the date shown on the poster
itself, and six panels, one per story. The stories were picked from the
day's reporting so the image covers the Americas, the Middle East, Europe,
Asia, science and markets in a single day.

| Panel | Story |
| --- | --- |
| Fort Hood execution | Nidal Hasan, the 2009 Fort Hood shooter, was executed by firing squad at Fort Hood, Texas — the US military's first execution by firing squad since World War II. |
| F-16 down in Hormuz | A US F-16 went down near the Strait of Hormuz; its pilot was rescued with the help of an unmanned naval vessel. |
| Missiles hit Kyiv | Russian missiles struck Kyiv and a dam across the Dnipro river, killing at least 12 people across Ukraine. |
| China samples asteroid | China's Tianwen-2 probe collected samples from near-Earth asteroid 2016 HO3 (Kamoʻoalewa), the smallest body ever sampled. |
| Nvidia misses filing | Nvidia missed its SEC quarterly filing deadline, citing "material weaknesses" in its internal controls. |
| Tunnel fire kills 26 | A truck fire inside a highway tunnel in Fujian, China, killed at least 26 people, most of them bus passengers. |

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (`/output` by default). A byte-for-byte copy
is deterministic: two runs write identical bytes.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
