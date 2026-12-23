# Provenance

Raw files from the Japan Meteorological Agency (JMA), retrieved 23 December 2026 with `python3 scripts/build.py --archive`. Shift-JIS, two columns: year, days. Linked as the CSV files on https://www.data.jma.go.jp/cpdinfo/extreme/extreme_p.html (the page builds its links in https://www.data.jma.go.jp/cpdinfo/extreme/js/extreme_p.js). Server's last-modified date for max35up and max30up: 29 October 2026.

| File | Measure | URL | sha256 |
|---|---|---|---|
| max35up_p.csv | Days with a high of 35°C or more (猛暑日) | https://www.data.jma.go.jp/cpdinfo/extreme/csv/max35up_p.csv | e7f72bd73c0f416459637e1acbd777c1e6c208f57e377d812fdb890133edc940 |
| max30up_p.csv | Days with a high of 30°C or more (真夏日) | https://www.data.jma.go.jp/cpdinfo/extreme/csv/max30up_p.csv | ff9c009dc5f7fb80661a0b92fa4ef07b5ad797370634146c4da73bd5ea65e8c0 |
| min25up_p.csv | Days with a low of 25°C or more (熱帯夜) | https://www.data.jma.go.jp/cpdinfo/extreme/csv/min25up_p.csv | 22961f2a3fa6db425fa08bad51b6e817c4102662a58bb8aa8b55eaad5ca5eea0 |
| min0down_p.csv | Days with a low under 0°C (冬日) | https://www.data.jma.go.jp/cpdinfo/extreme/csv/min0down_p.csv | 4ae05255206f34286ac990630b51e04e7ea921f9686f97654b4f16982252c196 |

Terms, from https://www.jma.go.jp/jma/en/copyright.html: "Information made available on the Japan Meteorological Agency website [...] may be used in accordance with the terms and conditions of use stipulated in Public Data License (Version 1.0), unless otherwise indicated by a specific rights notice." And: "The Terms of Use are compatible with the Creative Commons Attribution License 4.0 [...] Content based on the Terms of Use may be used under the CC License in lieu of the Terms of Use." Edited content must cite the source, say it was edited and not look like the government's own.

Robots: www.data.jma.go.jp and www.jma.go.jp have no robots.txt (404). The home page and the extremes page show no consent or terms pop-up. Some requests stall; the build script waits and retries.

## Evidence for the page

- Stations and definitions: extreme_p.js. The 13 stations are Abashiri, Nemuro, Suttsu, Yamagata, Ishinomaki, Fushiki, Choshi, Sakai, Hamada, Hikone, Tadotsu, Naze and Ishigakijima, chosen for relatively little urban influence, long records and even spread. Each year's value is the total over all stations converted to a figure per station.
- JMA's own comparisons, same file: 35°C, 2.9 more days per 100 years (1910-2025), about 3.2 a year in 1996-2025 against about 0.8 in 1910-1939; 30°C, 10 more per 100 years, about 45 against 35; nights, 21 more per 100 years (1929-2025), about 26 in 1996-2025 against 12 in 1929-1958; frost days, 18 fewer per 100 years, about 51 against 67. All significant at 99%.
- Station moves and the 9am day boundary: Climate Change Monitoring Report 2023, https://www.jma.go.jp/jma/en/NMHS/ccmr/ccmr2023.pdf, section 2.3.3 and footnote 26. In that report the nights series started in 1910; the current file starts in 1929 and the page gives no reason.
- Release timing: https://www.data.jma.go.jp/cpdinfo/monitor/koshin_list.html lists these series as yearly, around February. The agency's news list shows the extremes page updated on 9 February 2026.
- Tokyo and Kyoto: https://www.data.jma.go.jp/cpdinfo/himr/csv/tmaxGE35/tmaxGE35_tk.csv (2025: 29) and tmaxGE35_ky.csv (2025: 61).
- Summer 2025 and global warming: topics section of https://www.data.jma.go.jp/cpdinfo/monitor/index.html (2025年のトピックス). The study also puts such heat at about once in 60 years in today's climate.
