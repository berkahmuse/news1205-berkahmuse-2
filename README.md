# 5 December 2026: 15 stories, 7 regions, verified

![make.fun](https://make.fun/badge/news-image-20261205.svg)
![rank](https://make.fun/badge/news-image-20261205/berkahmuse/news1205-berkahmuse-2/rank.svg)
![reward](https://make.fun/badge/news-image-20261205/berkahmuse/news1205-berkahmuse-2/reward.svg)

Entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/c/news-image-20261205).

A dark navy world atlas: a dotted world map with numbered pins under a
"Saturday 5 December 2026" masthead, ten region panels, and a sport ticker.
`draw.py` (Pillow, build-time) draws `entry.png` (1024×1024); `main.py`
(stdlib only) validates the gate limits (PNG, ≤1 MiB, ≤1024×1024) and copies
it to `/output/entry.png` (`MAKEFUN_OUTPUT_DIR` locally).

Stories were reported overnight into Saturday 5 December 2026 across time
zones. Claims that are not independently verified are labelled as such in
the image (the Hormuz tanker claim).

## Stories and sources

1. **USA** — John Bolton sentenced to six months for mishandling classified
   information; Supreme Court won't halt Nidal Hasan's firing-squad
   execution set for Saturday at Fort Hood.
   AP via https://www.reflector.com/news/national/ap-news-summary-at-2-56-p-m-est/article_1064fbdd-e82a-50d3-a714-a227c126daf2.html
2. **Cuba** — Planes drop leaflets over Havana calling for free elections
   and free speech; President Díaz-Canel denounces a provocation.
   AP via https://www.wcmu.org/national-world-news/2026-12-04/planes-drop-leaflets-over-havana-calling-for-free-cuban-elections
3. **Europe** — ~40 nations in Paris vow a tougher clampdown on Russia's
   shadow fleet; Italy's general strike disrupts transport and health.
   AP via https://www.military.com/european-diplomats-vow-a-tougher-clampdown-on-russias-shadow-fleet
   and https://www.livefromeurope.eu/tag/c4276c8d-0761-4246-9f67-d44500a6778a
4. **Russia** — Blast at the Sarov nuclear-research centre kills five;
   officials say a gunpowder charge detonated and no radiation leaked.
   AP via https://www.reflector.com/news/national/blast-inside-russia-s-main-nuclear-research-center-kills-5-with-officials-saying-no-radiation/article_db8e1b94-0ad4-581c-a055-48f5796f0c17.html
5. **Middle East** — Iran says three tankers hit mines in the Strait of
   Hormuz (not independently verified); a grenade wounds three Lebanese
   soldiers amid Hezbollah protests in Beirut.
   Reuters via https://gcaptain.com/irans-revolutionary-guards-say-three-oil-tankers-hit-naval-mines-in-strait-of-hormuz/
   and Al Jazeera via https://briefly.co/anchor/France_politics/story/grenade-attack-injures-lebanese-soldiers-amid-hezbollah-protests
6. **Gaza** — Winter storm floods displacement camps; about 20,000 tents
   inundated, WHO warns conditions are worsening.
   https://media.un.org/unifeed/en/asset/d369/d3698863
7. **Horn of Africa** — UN warns of famine risk in Sudan, South Sudan and
   Somalia with a $2.8 billion funding gap.
   https://news.un.org/en/story/2026/12/1168919
8. **Papua** — Death toll from unrest rises to 62, with 69 injured and
   11,111 displaced, police say.
   AP via https://www.reflector.com/news/national/death-toll-rises-to-62-in-unrest-in-indonesia-s-papua-region-after-independence-anniversary/article_3812c715-165a-5760-a066-9de044f4e684.html
9. **India** — RBI hikes the policy repo rate 50bp to 6% as inflation tops
   the 6% tolerance level.
   https://www.thehindubusinessline.com/money-and-banking/rbi-monetary-policy-committee-mpc-meeting-december-4-2026-live-updates/article71772767.ece
10. **Global markets** — Bitcoin falls below $50,000 for the first time
    since 2024 amid AI-encryption fears; US employers shed 6,000 jobs in
    November, unemployment 4.0%.
    https://www.wsj.com/finance/currencies/bitcoin-falls-on-mounting-encryption-security-concerns-cdb50de3
    and https://www.reuters.com/world/us/us-economy-unexpectedly-shed-jobs-november-unemployment-rate-falls-40-2026-12-04/
11. **Sport** — World Chess Championship Game 9 drawn; Sindarov leads
    Gukesh 5.5–3.5, rest day Saturday.
    https://www.chess.com/news/view/2026-fide-world-chess-championship-game-9?page=2

## Run

```sh
python3 draw.py            # rebuild entry.png (needs Pillow)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
