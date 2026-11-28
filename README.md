[![make.fun entry](https://make.fun/c/news-image-20261127/badge.svg)](https://make.fun/bounty/news-image-20261127)

# Sum up 27 November's world news in one image

Entry for make.fun bounty "Sum up 27 November's world news in one image" — slug `news-image-20261127`, URL https://make.fun/bounty/news-image-20261127 — $100, ends Sun, Nov 29, 2026, 12:00 AM UTC (07:00 WIB).

## What it does
One image, 1024x1024 PNG, summarising Friday 27 November 2026 world news in 6 stories:

1. EU fails to agree €45bn Ukraine loan — Associated Press
2. US disables second ship in Iran blockade — US military
3. Russia launches 155 drones overnight — Kyiv Post
4. Houthi strike hits Aramco refinery — Reports, 27 Nov 2026
5. Israeli strikes kill 10 Palestinians — Hospital officials
6. Congo Ebola passes 12,000 cases — Congo health ministry

## How it works
Entrypoint: `main.py` (Python 3.13, standard library only, no network) copies the bundled `entry.png` to `/output/entry.png`. Running it twice writes identical bytes.

## Run
```
python3 main.py
```

## License
MIT License — see LICENSE.

## Author
Handle: @jajang-alucard
GitHub: alucardjajang-droid
Solana wallet for USDC rewards: 7RBRMFPC37WgVmEUiUvbZeQ8m2S1kSUyTCcJUJ3BM9sn
