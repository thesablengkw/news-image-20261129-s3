# MEASUREMENTS-S3 — news-image-20261129 S3 (density attack)

## Output
- entry.png: 161772 bytes (limit 1,048,576: PASS)
- sha256: bddea17dd5cde2307ebfb01af31984ef62b20a7cb5443f958cdf892c11139e5c
- dimensions: 1024x1024
- content ends at y=1019 (limit 1020: PASS)
- OVERFLOWS (script-tracked): 0

## Type sizes achieved (floors)
- hero headlines: 38px Serif Bold (floor 38) — lines: H1=4, H2=3, H3=4
- hero key numbers: 34px Serif Bold red (floor 34)
- hero body: 15px, max 2 lines (all heroes wrapped to <=2 lines)
- hero WHY: 13px, 1 line
- secondary headlines: 30px Serif Bold (floor 30), max 2 lines — lines: C4=2, C5=2, C6=2, C7=2, C8=2
- secondary key line: 14px bold red (floor 14)
- stat numbers: 30px Serif Bold (floor 28)
- no body text on secondary cards
- fonts used: {'serif_bold': '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', 'sans_bold': '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', 'serif': '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf', 'sans': '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'}

## 300px survival (scaled px = size x 300/1024)
- hero 1 headline 38px -> 11.1px @300 (4 lines) SURVIVES; key 34px -> 10.0px @300 SURVIVES; body 15px -> 4.4px @300 (below legibility, expected)
- hero 2 headline 38px -> 11.1px @300 (3 lines) SURVIVES; key 34px -> 10.0px @300 SURVIVES; body 15px -> 4.4px @300 (below legibility, expected)
- hero 3 headline 38px -> 11.1px @300 (4 lines) SURVIVES; key 34px -> 10.0px @300 SURVIVES; body 15px -> 4.4px @300 (below legibility, expected)
- secondary 4 headline 30px -> 8.8px @300 (2 lines) SURVIVES (bold serif); key 14px -> 4.1px @300 (below legibility, expected)
- secondary 5 headline 30px -> 8.8px @300 (2 lines) SURVIVES (bold serif); key 14px -> 4.1px @300 (below legibility, expected)
- secondary 6 headline 30px -> 8.8px @300 (2 lines) SURVIVES (bold serif); key 14px -> 4.1px @300 (below legibility, expected)
- secondary 7 headline 30px -> 8.8px @300 (2 lines) SURVIVES (bold serif); key 14px -> 4.1px @300 (below legibility, expected)
- secondary 8 headline 30px -> 8.8px @300 (2 lines) SURVIVES (bold serif); key 14px -> 4.1px @300 (below legibility, expected)

## Sub-300px word budget (all text rendered below 14px)
- counted strings: 32
- words: 193 (target <=297)
- vs S2's 496 words: 61.1% reduction (target >=40%)
- counting method: whitespace-separated tokens of every string rendered at <14px (kickers omitted entirely; stat labels, chips, tags, sources, WHY lines, timeline, DATE CHECK, legend, footer)
- breakdown: hero WHY 23 + hero chips/sources 21 + secondary chips/tags 26 + stat labels 15 + timeline 26 + DATE CHECK 39 + legend 17 + footer 26 = 193 (recomputed by the script at build time)

## Illustration checklist (literal scene on EVERY card)
- H1 Spain: seat-bar chart (PP 132 / PSOE 116 / Vox 52 heights) + ballot box
- H2 Hormuz: supertanker + mine + flames + smoke over the strait
- H3 Myanmar: jets + wedding venue (arch, roof) + market stall
- C4 Taiwan: ballot box + ballot paper + green check + flags
- C5 Ukraine: night sky + drones + interception bursts + skyline
- C6 Victoria: parliament (pediment, dome, columns) + ballot box
- C7 Kunar: school + blast starburst + dust
- C11 Switzerland: mountains + ballot box with Swiss cross
- hero illustration height: 175px of a 470px hero card (~37%)
- secondary illustration height: 50px of a 164px card
- dotted world map: 8 numbered pins, one per kept card only

## Facts / cuts (vs task brief, for the record)
- Spain: ONE provisional set only (PP 132 / PSOE 116 / Vox 52, PP+Vox 184/350, 99% counted, PROVISIONAL chip). Hero body drops the 'eight over a majority' and concession clauses for the 2-line floor.
- Hormuz hero body drops the 'one east of the strait' clause and the late-Saturday third claim for the 2-line floor; the third tanker is covered only in DATE CHECK as Monday news.
- Ukraine: SUNDAY figures only (140 in / 101 down). No Saturday figures anywhere.
- DROPPED entirely: Netanyahu talks, El Nino floods, Gaza, OPEC+, Mike Love, wire.
- DATE CHECK shortened: 'reported Mon, not Sun' -> 'Mon', ', not today' dropped; all 8 left-out items kept with their dates.
- HOW SURE legend shortened to one line (OFFICIAL / REPORTED / CLAIM only).

## Pod-sim
- Run 1: `MAKEFUN_OUTPUT_DIR=/tmp/podsim-s3-a python3 -S -P -s main.py` — exit 0
- Run 2: `MAKEFUN_OUTPUT_DIR=/tmp/podsim-s3-b python3 -S -P -s main.py` — exit 0
- Both outputs byte-identical to committed entry.png:
  sha256 bddea17dd5cde2307ebfb01af31984ef62b20a7cb5443f958cdf892c11139e5c (161,772 bytes)
- main.py is stdlib-only, never raises, always exits 0.
