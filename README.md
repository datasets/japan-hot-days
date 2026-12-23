Thirteen weather stations across Japan averaged ten days of 35°C (95°F) or more in 2025, the most in a series that starts in 1910. The average for 1910 to 1939 was less than one a year. The Japan Meteorological Agency chose these stations because city growth has affected them relatively little.

## What stands out

- **Each of the last three years broke the record for days of 35°C.** 2023 had 7.8, 2024 had 8.5 and 2025 had 10.2. Eight of the ten highest years have come since 2010; the other two are 1994 and 1942.
- **Days of 35°C are four times as common as they were.** The agency compares the last 30 years, about 3.2 a year, with the first 30, about 0.8.
- **Hot nights have doubled**, from about 12 a year in 1929 to 1958 to about 26 in the last 30 years. The record is 45.5, in 2024; 2025 came second with 43.
- **Frost days are down by almost a quarter**, from about 67 a year in 1910 to 1939 to about 51 now.

## Data

`hot-days.csv` has one row per year from 1910, each figure an average per station:

- days with a high of 35°C or more
- days with a high of 30°C or more, which include the days of 35°C
- days whose low was 25°C or more ("tropical nights"), from 1929
- days with a low under 0°C

## Caveats

- **This is not a national total or a big-city figure.** The 13 stations run from Abashiri in the far north to Ishigaki in the far south. Many big cities are much hotter: in 2025 [Tokyo had 29 days of 35°C or more and Kyoto had 61](https://www.data.jma.go.jp/cpdinfo/himr/himr_tmaxGE35.html).
- **Two stations that moved are left out.** The agency's temperature series uses 15 stations. It drops Iida and Miyazaki here because [daily readings are hard to correct for their moves](https://www.jma.go.jp/jma/en/NMHS/ccmr/ccmr2023.pdf) in 2002 and 2000.
- **A hot night is counted from the whole day's low**, not the night's alone. A day that cools below 25°C in the evening does not count.
- **From 1953 to 1963 the day was measured from 9am, not midnight.** The agency estimates that this left out about 4.6 frost days a year and added about 0.5 hot nights.
- **The counts do not show the cause.** A separate study by the agency's research institute and a science ministry programme looked at the average temperature of summer 2025. It found that a summer that hot [would hardly have been possible without global warming](https://www.jma.go.jp/jma/press/2509/05b/kentoukai_bessi20250905.pdf) (in Japanese).

## Source and licence

Based on "[Long-term changes in extremes such as heavy rain and extremely hot days](https://www.data.jma.go.jp/cpdinfo/extreme/extreme_p.html)" (Japan Meteorological Agency, in Japanese). DataHub joined the agency's four files into one table and did not change the values. The agency's [terms](https://www.jma.go.jp/jma/en/copyright.html) apply Japan's Public Data License 1.0 and allow use under Creative Commons Attribution 4.0 instead.

See also [Kyoto cherry blossom dates](https://datahub.io/core/kyoto-cherry-blossom).

## Upkeep

Updated annually. The agency adds each new year around February, so 2026 is not here yet. A job checks every month.
