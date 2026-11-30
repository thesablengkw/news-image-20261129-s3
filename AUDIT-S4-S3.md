# SA4 INDEPENDENT AUDIT — news-image-20261129 S3 (repo-s3/)

Auditor: SA4 (did not build this entry). Date: Mon 2026-11-30 ~13:05 WIB.
Candidate: `entry.png` sha256 `bddea17dd5cde2307ebfb01af31984ef62b20a7cb5443f958cdf892c11139e5c`,
161,772 B, 1024×1024, RGB. Claimed hash/size verified independently (`sha256sum` + `stat`).
Sources read: `FACTS-S1.md` (sole truth), `CRITIC-S3.md`, `MEASUREMENTS-S3.md`,
`GATE-MAP.md`, `repo-s3/build_page.py` (full), `repo-s3/main.py`, `repo-s3/README.md`,
`repo-s3/LICENSE`. Render viewed in full at 1024px and at true 300px
(`preview-300.png`, `zoom300-top.png`, `zoom300-bottom.png`) by the auditor's own eyes.

## VERDICT: 7/7 CHECKS PASS — ZERO FIRE-BLOCKERS — RECOMMENDATION: FIRE

No execution-risk notice was drawn by any sub-command in this audit; all work stayed
inside `~/workspace` (one read-only probe script in `/tmp/s4_probe.py`, pod-sim outputs
in `/tmp/podsim-s4a|b`). No repo file was edited; only this audit file was written.

## CHECK 1 — Facts/dates vs FACTS-S1.md: PASS (with recorded non-blocker deviations, see §8)

Every printed string in `build_page.py` data constants was read, plus a line-by-line
visual read of the full render. Verified correct:

- **Spain:** ONE provisional set only — PP 132 / PSOE 116 / Vox 52, PP+Vox 184/350,
  99% counted, `PROVISIONAL · 99% COUNTED` chip. No tracker figures (133–134 / 185–186)
  anywhere; read-only probe confirms tokens `133`/`185` absent from all data constants.
- **Ukraine:** Sunday figures only — `140 IN · 101 DOWN`. No `162`/`141`/`1,246`/`1,017`
  anywhere (grep + probe of the full data blob: all absent). Stat strip `140` matches.
- **Myanmar:** `70+ DEAD`, body `21 dead at a Moe Bye wedding, 24 in Mrauk-U, 29 at a
  Magway school` — 21+24+29 breakdown present. (Qualifier note in §8.4.)
- **Swiss:** `YES 54.3%` (hero key + stat strip). **Taiwan:** `KMT 11, DPP 10`,
  `NUCLEAR YES 7.4M`. **Victoria:** `COALITION 58`. **Kunar:** `10 DEAD · 110 HURT`,
  chip `SAT 28 NOV · TOLL SUN` (early 7/99 figures correctly absent).
- **Hormuz:** CLAIM-framed throughout — headline "Iran says mines", body "Iran claims
  two tankers hit mines Sunday", source `Mehr/Tasnim via ANI, Anadolu`, chip
  `REPORTED SUN` exactly as FACTS-S1 prints it. Third tanker appears ONLY in DATE CHECK
  as Monday news (`Third Hormuz tanker Mon`) — correct per FACTS-S1 correction C8.
- **DATE CHECK:** all 8 left-out items present with correct dates (LA quake Sat, Georgia
  rally Sat, France recession Fri, US bank failure Fri, Black Friday Fri, Macy's parade
  Sat, Third Hormuz tanker Mon, SCOTUS AR-15 Wed 2 Dec). (Figure drops in §8.2.)
- **Timeline:** `OVERNIGHT 140 drones, 101 down` · `00:21 Taiwan count completes: KMT 11,
  DPP 10` · `MORNING IRGC mine claim: supertanker hit off Khasab` · `EVENING Spain
  provisional: PP 132` — clock time 00:21 exact; FACTS-S1's 5th "DAY" item (Spain /
  Switzerland / Ecuador votes amid floods) is dropped as part of the deliberate 8-story
  cut, not falsified.
- **Footer verbatim:** "Every story happened or was first reported on Sunday 29 November
  2026, and is dated on its card where it differs. No speculation shown as fact." —
  character-identical to FACTS-S1. Masthead date `Sunday 29 November 2026` correct.
- **Map:** 8 numbered pins in code (`PINS`, one per kept card), pins visible on the render.

### Flagged items (a) and (b) — judged NON-BLOCKERS for a final shot

- **(a) H2 body drops "one east of the strait" and the late-Saturday Artesh claim.**
  CONFIRMED present in S3 body: "Iran claims two tankers hit mines Sunday — a 2M+ barrel
  supertanker off Khasab." Comparison with `repo-s2/build_page.py` confirms this IS a
  partial revert of S2's completeness fix — S2's 3-line body read "...2M+ supertanker off
  Khasab, one east of strait; Sat: one mined, ablaze, two turned back." The revert buys
  the 2-line body floor. **Not a blocker:** nothing printed is false; the claim stays
  correctly attributed and CLAIM-framed; the omitted material is a location detail of the
  second tanker and a secondary incident inside an already-covered story. The S1 SA4
  judged the identical omission non-blocking, and the omission creates no criterion-3/4
  risk (no falsehood, nothing implausible). It is strictly smaller than the deliberate,
  already-accepted 21→8 breadth bet that defines S3.
- **(b) H1 body drops "eight over a majority" + concession clause.** CONFIRMED: body is
  "Provisional, 99% in: PP 132, PSOE 116, Vox 52 — PP+Vox 184 of 350." Comparison with
  S2 shows this is NOT a revert — S2's H1 body ("...PP+Vox 184 of 350 — a majority.")
  also lacked both the "eight over" figure and the concession clause. S3 is marginally
  thinner still (it also drops S2's qualitative "— a majority" tail), and the "eight over"
  arithmetic is nowhere recoverable from the image (the 176 majority threshold is not
  printed anywhere, including the stat label `PP+VOX SEATS / 350`). **Not a blocker:**
  every figure printed is correct; the outcome is fully conveyed by headline ("PP wins,
  Vox enters government") + WHY ("Far right in power — first since Franco") + key
  numbers; no false statement results. The missing clause is completeness, not accuracy,
  and the final-shot standard is about not shipping a falsehood — none is shipped.

## CHECK 2 — Typography floors: PASS

Verified from `font()` calls in `build_page.py` AND the render (line counts re-measured
with real font metrics at actual card widths by the read-only `/tmp/s4_probe.py`):

- Hero headlines `F_serif_b(38)` Serif Bold ≥38px ✓ — lines H1=4, H2=3, H3=4 (no cap
  in the brief; no clipping, `draw_lines` max 4 respected, 0 overflows).
- Hero keys `F_serif_b(34)` red ≥34px ✓ — `PP 132 · VOX 52`, `2M+ BARRELS`, `70+ DEAD`.
- Hero body `F_serif(15)`, ≤2 lines ✓ — all three heroes exactly 2 lines.
- Hero WHY `F_serif(13)`, 1 line ✓ — all three exactly 1 line.
- Secondary headlines `F_serif_b(30)` Serif Bold ≥30px, ≤2 lines ✓ — C4=2, C5=2, C6=2,
  C7=1, C8=1 at actual widths (see §8.5 on the MEASUREMENTS line-count error for C7/C8).
- Secondary key line `F_sans_b(14)` ≥14px ✓ on all 5. Stat numbers `F_serif_b(30)` ≥28px ✓.
- No body text on any secondary card ✓ (key line + chip + tag only, confirmed visually).

## CHECK 3 — 300px survival (auditor's own viewing): PASS

From `preview-300.png` + `zoom300-top.png` + `zoom300-bottom.png`, viewed directly:

- Masthead `THE WORLD IN ONE DAY` + `Sunday 29 November 2026` legible ✓.
- All 6 stat numbers readable: `184`, `70+`, `2M+`, `140`, `10/110`, `54.3%` ✓.
- 3/3 hero headlines decipherable as words + 3/3 red key numbers legible ✓.
- 5/5 secondary headlines decipherable as words ("Taiwan count ends: KMT 11, DPP 10",
  "Labor's 12 years end in Victoria", "School blast: 10 dead, 110 hurt",
  "Drone war grinds on into Sunday", "Swiss vote yes to looser arms exports") ✓.
- The bottom furniture strip (map/timeline/DATE CHECK/legend/footer) is small at 300px as
  designed; no story's sole fact lives there. The builder's survival claim is confirmed,
  not merely trusted.

## CHECK 4 — main.py contract + pod-sim (re-run by auditor): PASS

- `main.py` imports only `os`, `shutil`, `sys` — stdlib-only ✓. It copies the committed
  `entry.png` next to it into `$MAKEFUN_OUTPUT_DIR` (fallback `/output`) via
  `shutil.copyfile`, wrapped in try/except returning 0 — never raises ✓.
- Pod-sim re-run by the auditor, twice, two different output dirs:
  `MAKEFUN_OUTPUT_DIR=/tmp/podsim-s4a python3 -S -P -s main.py` → exit 0;
  `MAKEFUN_OUTPUT_DIR=/tmp/podsim-s4b python3 -S -P -s main.py` → exit 0.
  Both outputs sha256 `bddea17dd5cde2307ebfb01af31984ef62b20a7cb5443f958cdf892c11139e5c`,
  161,772 B — byte-identical to the committed `entry.png` ✓ (matches the claimed hash).

## CHECK 5 — Authorship pre-check: PASS

- All 10 files in `repo-s3/` have mtimes today, Mon 2026-11-30 05:55–05:57 UTC
  (12:55–12:57 WIB): `build_page.py` 05:55, `entry.png`/`preview-300.png`/zooms 05:56,
  `LICENSE`/`README.md`/`main.py`/`MEASUREMENTS-S3.md` 05:56, `CRITIC-S3.md` 05:57 —
  authored in-session today ✓.
- Grep over `build_page.py`, `main.py`, `README.md`, `MEASUREMENTS-S3.md`, `CRITIC-S3.md`
  for `Saturday 28 November` / `28 November` / `Shakahola` / `Mackenzie` / `20261128` /
  `Thanksgiving` / `Kenya`: **zero hits** (exit 1) ✓. `strings entry.png` for the same
  set: **zero hits** ✓. (Legitimate FACTS-mandated date chips `SAT 28 NOV`,
  `OVERNIGHT 28–29 NOV`, `STRIKES 26–28 NOV` are present and are not in the banned set.)

## CHECK 6 — LICENSE + README: PASS

- `LICENSE` byte-identical to `repo-s2/LICENSE`: 1,069 B, sha256
  `67af296380461aab555912a0d5c9e37da8be8a3f8341083162fceebc1011cd1a`, MIT
  ("MIT License", Copyright (c) 2026 thesablengkw) — OSI ✓.
- README has 3 make.fun badges. Badge 1 is the generic competition badge
  (`make.fun/badge/news-image-20261129.svg`, no repo name by design — same pattern the
  S2 SA4 audit passed). Badges 2–3 carry the EXACT repo name `news-image-20261129-s3`
  inside their URLs: `.../thesablengkw/news-image-20261129-s3/rank.svg` and
  `.../thesablengkw/news-image-20261129-s3/reward.svg` ✓ (verified inside each URL, not
  by count; no S1-style wrong-name repeat).
- Byte size stated in README (`161,772 bytes`) matches the actual `entry.png` (161,772 B) ✓.

## CHECK 7 — Size/limits: PASS

- `entry.png` 1024×1024 (verified via PIL), 161,772 B ≤ 1,048,576 B ✓.
- Overflow 0: builder's script record (0), re-confirmed by the auditor's read-only probe
  (`build()` re-run in-process from `/tmp`, `end_y=1019` ≤ 1020, `OVERFLOWS=[]`), and by
  visual check of the full render — no text clipped at any card edge, footer included ✓.
- Sub-300px word count re-computed by the probe from the live `SUB14` list: 32 strings,
  193 words — matches MEASUREMENTS-S3 exactly ✓.

## §8 — NON-BLOCKERS FOR THE RECORD (top 3, plus minor notes)

1. **(a)+(b) hero-body omissions (Check 1).** H2 drops the east-of-strait location and
   the late-Saturday Artesh claim (partial revert of S2's fix); H1 drops "eight over a
   majority" and the concession clause (carried over from S2, marginally thinner). Judged
   non-blockers: omissions, not falsehoods; see Check 1 reasoning. If a future edition
   restores either, it must not break the 2-line body floor.
2. **HOW SURE legend is NOT verbatim vs FACTS-S1.** Printed: "HOW SURE: OFFICIAL =
   authorities on record · REPORTED = one wire · CLAIM = unverified claim". FACTS-S1
   prints the full four-tier legend including `CONFIRMED — two or more wires agree` with
   fuller definitions. Non-blocker: no card in S3 uses the CONFIRMED tag, and the three
   printed definitions are accurate shortenings of the tags actually used. Recorded
   because the brief asked for the legend verbatim — the deviation is disclosed, not hidden.
3. **DATE CHECK drops two figures + a measurement inaccuracy.** DATE CHECK keeps all 8
   items and dates but drops `M5.0` (LA quake) and `$13.1B` (Black Friday) — items/dates
   intact, nothing falsified, non-blocker. Separately, MEASUREMENTS-S3 claims secondary
   headline lines "C7=2, C8=2", but at the actual wide-card width (473px) both are 1 line
   — the script's `headline_lines()` helper measured all secondaries at 306px. Harmless
   direction (fewer lines than claimed), but the measurement file is inaccurate on that point.

Minor notes (not in the top 3): H3 body drops the qualifier "at least" before "24 in
Mrauk-U" (FACTS-S1: "at least 24") — the printed 24 is consistent with the lower bound
and the headline/stat use the safe `70+`, so no falsehood, but the qualifier should be
kept in future editions. Moscow's Sunday claim of 1,017 Ukrainian drones downed (FACTS-S1
C5 body, CLAIM) is absent entirely from S3 — a cut consistent with the no-body-text
secondary design, not an error.

## FIRE RECOMMENDATION

**FIRE.** 7/7 checks PASS, zero fire-blockers. The entry is fact-clean against FACTS-S1
(no wrong figure, date, or attribution anywhere), meets every typography floor, survives
300px on all 8 stories by the auditor's own viewing, passes the pod-sim double-run
byte-identical, passes authorship, LICENSE/README, and size gates. The known risks are
the deliberate ones already accepted for S3 — the 21→8 breadth cut and the two hero-body
omissions judged above — not hidden defects. The A/B in CRITIC-S3.md (clear win on the
density/craft axis, zero reversals) is consistent with what the auditor sees at 300px.
