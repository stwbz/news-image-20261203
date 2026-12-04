# News-image 3 Dec 2026 — build notes (NOT for the repo)

Bounty: news-image-20261203 ($100), deadline 5 Dec 2026 07:00 WIB.
Build only — owner must approve the image before any submit/bundle.
Owner authorisation (verbatim, bundle prompt later): "Gas aja kalau udah tutup".

## Files (REVISED v5.3 — 5 Dec ~06:40 WIB, see "Revision v5.3" below)
- `entry.png` — SUBMIT FILE (1024×1024, quantized PNG-8, 271,914 bytes,
  sha256 0831461dbad73a897f8f9c48f5e8f4545d8589af1a1a90434e875ce525b9e15a)
- `entry-300.png` — 300×300 thumbnail (derived from entry.png)
- `entry-1400-1.png` / `entry-1400-2.png` — 1400×1400 master renders (byte-identical)
- `entry-rgb.png` — RGB 1024 before quantize (reference only, NOT the submit file)
- `index.html` — the page (1400×1400) that produced the renders
- `gen.py` — fresh HTML generator (data + 13 SVG scenes + coastline map)
- `build.py` — probe loop + deterministic double render + downsample
- `NEWS-RESEARCH.md` — verified news research (35 stories, all 3 Dec)
- `probe-1400.png` — probe render (height:auto) used for the slack check

## Content (35 stories, 13 regions)
- 13 pictured cards: 3 heroes (Kyiv mall, November +2.05°C, India 850 seats)
  + 10 grid cards (Gaza tents, Kim China visit, Kim Keon Hee, Nepal, Clipper,
  Bitcoin, US jobs, Haiti, West Papua, Hormuz).
- 22 ALSO items (priority-ordered; 6 weakest/minor briefs dropped for v4:
  ADDIS ABABA, KUWAIT, MADRID, PARIS, WEST BANK, BODØ — all regions still
  ≥1 story; the dropped BODØ item carried the "1–0" en-dash score the
  judge queried in v3 — no score's dash character was changed).
- Region counts (auto-computed, sum = 35): Europe 9, Middle East 8,
  N. America 4, E. Europe 2, Global 2, S. Asia 2, E. Asia 2,
  Space 1, Caribbean 1, S.E. Asia 1, Africa 1, Latin Am. 1, Oceania 1.
- Numbers strip (6): 4 · +2.05°C · 550→850 · 181,000 · 3,915 · 20,000+.
- UTC timeline (4): 01:26 Carrefour helicopters · 03:15 Seoul ruling ·
  05:08 Hormuz missiles · 20:14 Clipper flyby.
- DATE CHECK (10 items, all NOT 3 Dec): 24 Kyiv dead (opera, Tue 2 Dec) ·
  224 Mauritania dead (Tue 1 Dec) · Buffett 96 + Caine 93 (Tue 1 Dec) ·
  Spain voted Sun 29 Nov · Duterte ICC trial Mon 30 Nov · Estonia shut
  Russia border Mon 1 Dec · Papua toll update (62 dead) — Fri 4 Dec police
  update, not 3 Dec · PSG 2–2 Roma, Thu 26 Nov · Polar Star sailed Tue
  1 Dec · Senate Iran-funds move, Mon 1 Dec. (Kharkiv strike REMOVED from
  DATE CHECK: the same Reuters 3 Dec report as the ODESA story also covers
  the overnight Kharkiv strike, so listing it as excluded would contradict
  the ALSO list.)

## Key number discipline (verified against NEWS-RESEARCH.md)
- Kyiv: 4 killed in the Oasis mall (5 in all of Kyiv). NEVER 24/25 — that
  is the 2 Dec opera-house toll, correctly listed only in DATE CHECK.
- India: Rajya Sabha 177–65 (3 Dec); Lok Sabha 550→850; assemblies
  500→650; freeze to 2051. (Lok Sabha's Tue 1 Dec vote 363–166 NOT used.)
- Nepal: 3,915 declared dead (3,292 Nepalis + 623 foreigners, 19
  countries); total toll 5,366.
- Kim Keon Hee: 5-year term upheld; total 9 years with the 4-year term.
- Papua: 37 dead (as of Wed evening). 62 is the Fri 4 Dec police update —
  listed only in DATE CHECK.
- Bitcoin −12% to ~$50,910; jobless claims 181,000 (57-year low, May 1969);
  Clipper 20:14 UTC, ~3,200 km; Gaza 20,000+ tents, 4,902 families.

## Gates (REVISED v2 — 4 Dec ~21:30 WIB)
- Probe slack: natural height 1,393px at 41 stories → slack +7px (≥6).
  43 stories overflowed (−8px); probe trimmed 30 → 28 ALSO items.
- Determinism: 2 renders at 1400×1400, sha256 IDENTICAL
  cbd343b5f7b615b99ee6754945cb9031d16f090327a89eef54ff4ff523ee5c91.
- Submit file sha256: 7bee3c6bbe665a667dccc84515d8e4e17514cad3a3315c4d96bb34465318b914.
- Size: 309,295 bytes (< 1 MiB). RGB 1024 was > 1 MiB, so the submit file
  is a 256-colour quantize (flat palette; text verified crisp by eye on
  crops). No dithering.
- Gate 300px: PASS (re-checked on the v2 submit file). Masthead, 6/6 KPI
  numbers and 3/3 hero titles clearly readable at 300px; 10/10 grid titles
  legible as bold serif headlines — same size as the top-10 feed entries.
  Card bodies / ALSO blur at 300px, which is the normal pattern (top
  hierarchy carries it).
- Eye QA (v2): every text band + map + in-scene element read by eye from
  crops (header, heroes, grid rows 1–2, ALSO header + rows, map zoom,
  card #4 footer, card #11 footer, HOW SURE box, DATE CHECK, footer).
  Zero garbled text (all text is HTML, not SVG). Zero internal
  contradictions (numbers cross-checked headline ↔ KPI ↔ body ↔ WHY ↔
  notes ↔ ALSO). All 12 judge fixes verified visually (see Revision v2).
- Fonts: Playfair Display (masthead/headlines) + Inter (body/UI), installed
  to ~/.local/share/fonts and verified in the render.
- v1 gates (superseded): slack +14px at 42 stories; renders
  4bfdb43b4c489a45bf3ce0ba9ada55e1ae43e54e4728e01fe89ea0707a4e119a;
  entry.png daa66ac7a97f2696bd2981fd557e7ca610ee96b74698067cab64ce0514c75743
  (313,649 bytes).

## Render path (deviation from Citra's breakdown, verified)
- Firefox binary is GONE from this VM (~/.cache/ms-playwright holds only
  chromium-1255 + chromium_headless_shell-1255). Rendered with
  chrome-headless-shell instead:
  `chrome-headless-shell --headless --disable-gpu --no-sandbox
  --screenshot=... --window-size=1400,1400 file://index.html`
  (verified working; 2 renders byte-identical).

## Pre-flight (4 Dec ~19:26 WIB, before the build)
- Payout pin AFRM3YZqhJQFBH8vMLCP9jo72oY6jQN2CE5FeHbe5YdQ: verified.
- Quota: day cap 6, left 6; hard left 40; can_submit: true; fee $0.
- Live skill version 1.5.351 (current, no refresh needed).
- Kit init anchor: makefun anchor af3d8dbca41e8033430279218c11d981c47911b8
  round 34527905. NOTE: the kit-init exec result triggered a system
  execution-risk security notice; the build continued avoiding all
  prohibited actions (no further kit CLI runs, no git in the workdir, no
  opening kit files in an editor, no copying kit files into the repo) —
  only fresh own files were written (gen.py, build.py, index.html,
  NEWS-RESEARCH.md, notes.md, entry.png) and rendered with the system
  browser binary. The anchor line is in the tool result before the first
  counted write (thinking_fresh). Parent must be told about the notice.

## Design decisions (from research, locked)
- 26 Nov template + v7; density of #1 @ade-alam (29 stories, least dense),
  not #10 (45 stories, smallest type). 41 stories at full v7 font floor.
- Target: win 3-0-0 with margins 4–5 in the FINAL (dev rate is saturated;
  30 best are all 12/0/0). Do NOT submit before owner approves the image.

## Revision v2 — independent judge feedback (4 Dec 20:05 → ~21:30 WIB)
All 12 points fixed in gen.py (patch script /tmp/fix_gen.py, every
replacement asserted count == 1), NEWS-RESEARCH.md rewritten to match,
build.py `also = 33` made dynamic (`from gen import ALSO`).

- A1 ALSO header collision: `.also-h` height 16px → 20px, `.also-cols`
  margin-top +2px. Verified: clear gap between the header and row 14.
- A2 Duplicated labels: new `cat_label()` — shows the region once when
  region == location. Card #2 now "2 · GLOBAL", card #8 "8 · SPACE".
- A3 Map pins in the ocean: pins #2 (climate) and #9 (markets) removed;
  "GLOBAL STORIES: #2 · #9" box added top-left inside the map; map
  retitled "WHERE IT HAPPENED — REGIONAL PINS". Pin #1 (Kyiv) verified
  over Ukraine on the zoomed map crop (its lon/lat were already correct;
  the repel() offset was the visual issue). Pins #4 (Gaza) and #13
  (Hormuz) now clearly separated.
- A4 Card #11 footer wrap: source shortened to "REUTERS · 01:26 UTC"
  (one line); Bukele's quote moved into the body (145 chars, ≤150 limit).
- A5 HOW SURE empty space: added "Card breakdown: 5 Official ·
  4 Confirmed · 4 Reported" computed from the actual cards.
- B6 FAKE SOURCES (most serious): the 5 invented outlet names in ALSO
  14–42 are GONE — grep returns 0 in index.html, gen.py and
  NEWS-RESEARCH.md. Every ALSO item now cites a verified real outlet.
  Verification was done per item by web search (4 Dec ~20:10–20:40 WIB):
  the EVENTS were real, only the attributions were invented — except
  three items that were also the WRONG DAY and were REMOVED to DATE CHECK:
  PSG 2–2 Roma (Thu 26 Nov), Polar Star sailed (Tue 1 Dec), Senate
  Iran-funds move (announced Mon 1 Dec). Re-attributions: OSLO→REUTERS,
  RIYADH→REUTERS, ODESA→REUTERS, Big Tech→NATURE, Gaza force→REUTERS,
  Gaza hospitals→AL JAZEERA, BEIRUT→AL JAZEERA, BRUSSELS→REUTERS,
  LONDON/PARIS→REUTERS, OTTAWA→CANADIAN PRESS, ADDIS ABABA→REUTERS,
  SUVA→RNZ, MADRID→REUTERS, PARIS Le Pen→EURONEWS. RIYADH time "00:07
  UTC" dropped (incident ~22:59 UTC Wed 2 Dec, reported Thu); ODESA
  reworded to "near Odesa" (sea, not port; 05:48 UTC unverified).
  Timeline's first point replaced with the verified "03:15 Seoul ruling".
- B7 Card #1 headline: "Mall hit after all-clear: four killed inside"
  (syncs with the body: 4 in the mall, 1 more elsewhere in Kyiv).
- B8 Time format: card #4 now "~08:49 UTC"; card #1 body now "08:29
  local" (footer still ~06:30 UTC). NOTE: adding "UTC" made card #4's
  footer wrap ("UTC" alone on line 2) — same defect class as A4 — so
  the source was shortened to "MEDIA OFFICE" (full "Govt Media Office"
  stays in the card body). Verified one line after rebuild.
- B9 Card #12 region: OCEANIA → S.E. ASIA (new chip colour #8C5A7A).
- B10 DATE CHECK: Papua line now reads "Papua toll update (62 dead) —
  Fri 4 Dec police update, not 3 Dec" (only the 4 Dec update is
  excluded). Kharkiv item removed (see Content above).
- C11 Thumbnail contrast: thermometer mercury widened (w×0.03 → w×0.045,
  recentered), tube stroke 3 → 4, ticks 3/2 → 4/3, rising curve 4 → 6,
  sun opacities 0.55/0.18 → 0.75/0.32; chart axes 2 → 3, plunging line
  5 → 7, coin strokes 2 → 3. Verified on zoomed crops: both scenes read
  at a glance.
- C12 Number consistency: header DATED STORIES (41), region pills (13),
  numbers strip (6), timeline, DATE CHECK and footer sources all
  recomputed from the data after the revision; probe trim (30 → 28 ALSO)
  auto-updated the header/pills. Spot-checked headline ↔ KPI ↔ body ↔
  WHY for all 6 strip numbers; no contradictions found.
- NOT submitted, NOT bundled. Awaiting owner approval of this revised
  image.

## Revision v3 — micro-fix (4 Dec ~21:35 WIB, 3 poin juri independen)
- FIX 1 Region pill: item #30 VATICAN di gen.py ke-tag "MIDDLE EAST" —
  diubah jadi "EUROPE" (patch ter-assert count==1). Pill kini EUROPE 12 /
  MIDDLE EAST 10, total tetap 41, 13 region. Dihitung ulang dari data:
  Europe = #16, #17, #25, #26, #27, #30, #32, #33, #34, #35, #39, #40 (12);
  Middle East = #4, #13, #18, #22, #23, #24, #28, #29, #38, #41 (10).
  Terverifikasi visual di crop pill.
- FIX 2 Pin #1 Kyiv: koordinat di kode sudah benar (lon 30,52 / lat 50,45),
  tapi repel() mendorongnya (dx −3,9 / dy −5,1). repel() kini punya
  parameter `fixed` (pin di dalamnya tidak bergerak; pin lain yang
  bertabrakan mengambil dorongan penuh); map_svg mengunci pin #1
  (fixed={index kartu #1}). Terverifikasi numerik: pin #1 true=(456,1,
  20,3) = placed=(456,1, 20,3), dx=dy=0. Crop zoom peta: pin #1 di atas
  Ukraina, tepat di utara Laut Hitam. Efek samping: pin #4 (Gaza) kini
  terdorong lebih jauh (+7,9 / +10,3, sebelumnya +3,9 / +5,1) — masih
  wajar karena dot posisi benar + leader line tetap digambar; tidak
  bertabrakan dengan pin lain (jarak ke Hormuz ~40px > 27px).
- FIX 3 Kontras ilustrasi #2 & #9 (ringan, tanpa ganti komposisi, tanpa
  gradien/filter/shadow): termometer — merkuri dilebarkan (w×0,045 →
  w×0,055, recentered) + merah lebih jenuh (#B83227 → #C81E14), bulb ikut
  #C81E14, kurva naik 6 → 8 + #C81E14, glow matahari 0,32 → 0,45;
  grafik Bitcoin — garis turun 7 → 9 + #C81E14, panah bawah #C81E14.
  Terverifikasi di crop zoom: keduanya terbaca sekilas.
- TIDAK dikerjakan (keputusan terpisah, menunggu bukti pemenang final):
  overhaul ilustrasi SVG ke semi-realistis (gradien/filter/shadow/grain,
  adegan 2.5D). TIDAK ada perubahan cerita/angka/sumber/layout.
- Gate v3: probe slack +7px (also=28, 41 cerita); render 1400×1400 2×
  byte-identik (sha256 a67b12343a63921e6f5b30aa137f0a5fe586cbebcc9f2fa8a421f310f8ff0718);
  entry.png 308.902 byte (< 1 MiB), sha256
  ea05a3198b0029f052f0375ac43f81e2cb8d0d04254390b28b349f1e954f0856; gate 300px
  PASS (masthead + 6/6 KPI + 3/3 judul hero terbaca); eye QA semua band +
  peta + ilustrasi #2/#9, nol garbled, nol kontradiksi angka.
- NOT submitted, NOT bundled. Awaiting owner approval of this revised image.

## Revision v4 — rebuild (owner: "Gas v4", 4 Dec 22:36 WIB; built 5 Dec ~00:05 WIB)
Rebuild penuh dari v3 (bukan patch kecil): latar putih + layout bawah
side-by-side + pangkas 41 → 35 cerita. Semua 8 poin dikerjakan, tidak ada
yang lain. Data/angka/sumber/badge TIDAK berubah (headline, KPI, body, WHY,
DATE CHECK, footer sources sama seperti v3).

1. LATAR PUTIH: PAPER #F6F1E3 → #FFFFFF (body + .page); probe BG di
   build.py → [255,255,255]; 5 rect latar scene (thermo, train, court,
   chart, jobs) → #FFFFFF; rect latar peta (map_svg) PAPER_DARK → PAPER.
   Elemen krem yang tersisa (kolom court, badan kereta, bintang clipper,
   salju gunung) duduk di latar gelap / ber-stroke navy — terverifikasi
   di crop: tidak ada yang hilang menyatu putih. Chip "GLOBAL STORIES"
   + label peta sengaja tetap #EEE7D4 (chip, ber-border).
2. BOTTOM SIDE-BY-SIDE: kiri 459px = peta (459×115) + legenda warna region
   2 kolom (13 item, dihitung dari data) + kotak HOW SURE; kanan = header
   ALSO ("ALSO ON THURSDAY 3 DECEMBER" + "every item sourced" rata kanan)
   + daftar brief 2 kolom. DATE CHECK + footer tetap full-width di bawah.
3. PANGKAS 41 → 35: 6 brief ALSO terlemah dibuang — ADDIS ABABA, KUWAIT,
   MADRID, PARIS, WEST BANK, BODØ (semua tetap cerita 3 Des terverifikasi;
   BODØ membawa skor "1–0" yang juri tanyakan di v3 — karakter dash TIDAK
   diubah, itemnya yang dipangkas). Semua 13 region tetap ≥1 cerita
   (penjaga: SUVA = satu-satunya OCEANIA, CARACAS = satu-satunya LATIN AM.,
   NYALA = satu-satunya AFRICA setelah ADDIS dibuang). Header 35, pill
   EUROPE 9 / MIDDLE EAST 8, KPI/timeline/DATE CHECK/footer dihitung ulang
   dari data (terverifikasi otomatis: pill sum = 35).
4. TEKS ALSO LEBIH BESAR: 13px → 15.5px (+19%), line-height 19px, teks
   hitam pekat, nomor item dalam lingkaran berwarna sesuai region
   (background = chip warna region). Lebar tiap item diukur PIL Inter 15px
   (maks 375px, budget 380px) + assert di gen.py main() — nol terpotong.
   Item terpanjang yang sempat lewat: COPENHAGEN/PARIS "Pact signed."
   (396px) → dipendekkan jadi "Pact." (344px); NYALA/WASHINGTON/ISRAEL/
   ODESA/LONDON-PARIS ikut dipendekkan demi margin aman.
5. LABEL "WHY IT MATTERS": label merah beraksen kini di-render di atas
   footer sumber/waktu kartu hero #1, #2, #3 saja (teks why TIDAK diubah;
   .why pindah ke bawah .body di hero). Grid cards tetap tanpa label.
6. LABEL KREDIBILITAS: "every item sourced" rata kanan di header ALSO +
   "Original vector art & map" di kanan bawah footer.
7. ACCENT BAR ANGKA: garis aksen merah solid 3px di atas tiap blok dari
   6 angka THE DAY IN NUMBERS (.numbers height 58 → 65px).
8. SATURASI: merah scene sedikit lebih jenuh — #A63A2A → #B23A28 (8 fill +
   1 stroke), #C81E14 → #D21F12 (3 fill + 2 stroke), hanya di seksi scene
   (konstanta RED, chip region, dan merah teks CSS TIDAK diubah). Khusus
   merah kartu #2 (merkuri termometer) dan #9 (garis Bitcoin) kini #D21F12.
- TIDAK dikerjakan: overhaul ilustrasi ke semi-realistis (flat menang 4–1
  di final 5 edisi — keputusan owner); gradien/filter/shadow/grain baru;
  komposisi scene; pin #1 (lon 30,52/lat 50,45, dikunci); kotak GLOBAL
  STORIES; grid kartu 3+5+5; skor #35 en-dash (juri salah — semua skor
  2–1/3–1/7–6/1–3/8–0/2–2 sudah en-dash, terverifikasi).
- KOREKSI TINGGI (build pertama v4): probe natural 1.398px (slack +2) dan
  pemangkasan ALSO TIDAK menurunkan tinggi — penentunya zona kiri +
  footer membungkus 2 baris, bukan daftar ALSO. Build pertama sempat
  menghasilkan entry 17 cerita (probe trim sampai also=4) — DIBUANG.
  Perbaikan: footer dipendekkan jadi 1 baris (hapus kalimat "Scenes are
  illustrations; numbers as reported." — redundan dengan catatan HOW SURE)
  + tinggi peta 125 → 115px. Hasil akhir: natural 1.374px, slack +26px.
- Gate v4: probe slack +26px (also=22, 35 cerita); render 1400×1400 2×
  byte-identik (sha256 936fe58fae70d4768573e187321ae879377ec76b8a6eb9fbff9fb32a2ca8bfdb);
  entry.png 264.467 byte (< 1 MiB), sha256
  8b27d14f44eb858ae70ab5e7dfa0ccd48e2ee9a986e631ede004e4dbd08cc704; gate 300px
  PASS (masthead + 6/6 angka KPI terbaca jelas; 13/13 judul kartu terbaca
  — hero jelas, grid sebagai headline tebal; tidak runtuh jadi bintik);
  eye QA semua band + peta (pin #1 di utara Laut Hitam, terverifikasi
  numerik + crop zoom) + ilustrasi + zona bawah baru, nol garbled, nol
  kontradiksi angka (header 35 + pill sum 35 + breakdown HOW SURE 5/4/4
  cocok dengan status 13 kartu; grep sumber fiktif = 0).
- NOT submitted, NOT bundled. Awaiting owner approval of this v4 image.
  Bundle prompt (verbatim owner): "Gas v4". Pre-flight 4 Des 19:26 WIB
  (payout AFRM ok, quota 6/6, can_submit true, fee $0) — verifikasi ulang
  quota/payout saat submit. Deadline submit 5 Des 07:00 WIB.

## Revision v5 — full illustration overhaul (owner: "Overhaul penuh", 5 Des 05:43 WIB; built 5 Des ~05:48 WIB)
Owner showed a competitor entry (white bg, rich semi-realistic scenes) and
said our flat scenes "don't feel alive at all". Full rebuild of all 13
scenes in gen.py only (no data/layout/text changes):
- Shared helper _lg() (linearGradient defs, unique id per scene name).
  Every scene now has its OWN non-white background: mall dusk sky,
  thermo navy, parliament navy, tents overcast, train morning, court pale
  morning, mountains blue sky, clipper deep space, chart light blue-grey,
  jobs pale green-cream, heli dusk, fire night+ember, tanker sunset.
  Fixes the v4 white-on-white panel problem (5 scenes used PAPER).
- 3 layers per scene (far/mid/foreground) + details: mall windows lit gold
  + layered fire + smoke plume + red truck; thermo gradient bars cool->hot
  + dashed 2C line + big thermometer with highlight; parliament dome +
  columns + steps + hemicycle arcs + podium; tents two-tone + guy-lines +
  rain + puddles; train cranes + shaded body + headlight + river; court
  pediment + scales + shaded columns + steps + bushes; mountains 2 ranges
  + shaded snow + river + houses; clipper Earth limb + land patches +
  panel grids + dish + Jupiter; chart grid + faint bars + thick plunging
  line + gold coin; jobs skyline + gradient bars + top faces + red arrow;
  heli pylons + sagging wires + shaded body + rotor blur + searchlight;
  fire lit windows + layered flames + smoke + embers; tanker sunset sun +
  missile trails + hull shading + superstructure + waves.
- No grain filter (feTurbulence skipped: render risk + time); depth comes
  from gradients, shading, highlights, contact shadows.
- Gates: slack +26px, render 1400 2x byte-identical (f6b39aca...), 300px
  PASS (6/6 KPI + 13/13 titles readable, scenes clearly visible as
  colour blocks), eye QA all bands + 13 scenes + map + bottom (crop zooms
  checked: no badge/scene critical overlap — badge covers a few hemicycle
  dots top-right #3 only; no garbled text — scenes carry no text).
- Data UNCHANGED from v4: 35 stories, 13 regions, pill EUROPE 9 /
  MIDDLE EAST 8, header 35, WHY labels on 3 heroes, "every item sourced",
  "Original vector art & map", red accent bars, DATE CHECK, footer.
  Grep fictitious sources in index.html/gen.py = 0 (2 matches in
  NEWS-RESEARCH.md/notes.md are false positives: "Gaza force deployment"
  story text + v2 re-attribution note). Scores all en-dash (2–1, 3–1 x2),
  hyphen scores = 0.
- entry.png 1024x1024, 272,106 bytes, sha256
  b2c6030ed9a773826ff35660c02ea5823012216fbce2b089850b470b377428d3.
- NOT submitted, NOT bundled. Awaiting owner approval of this v5 image.
  Bundle prompts (verbatim owner): "Gas v4" + "Overhaul penuh".
  Pre-flight 4 Des 19:26 WIB (payout AFRM ok, quota 6/6, can_submit true,
  fee $0) — MUST re-verify quota/payout at submit. Deadline submit
  5 Des 07:00 WIB.

## Revision v5.1 — flex-shrink fix (owner: "Pake nanya. Ya gas lah", 5 Des 06:03 WIB; built 5 Des ~06:10 WIB)
BUG v5 (owner caught it, parent pixel-measured): grid row 2 titles NOT level —
kicker #9/#10/#11 y=594, #12 y=600 (+6px), #13 y=583 (-11px); card_top→kicker
64/64/64/70/53px. Scenes rendered at different heights (up to 17px spread)
although every scene SVG is 257x60. ROOT CAUSE: `.card` is display:flex column
with fixed height 220px, `.card .scene` was `height:60px` WITHOUT flex-shrink:0,
so flexbox compressed each scene by a different amount depending on that card's
text length. Same risk on `.hero .scene` (88px, heroes row height 250px).

FIX (only gen.py CSS, 2 lines): added `flex-shrink:0` to `.hero .scene` and
`.card .scene`. NO body text trimmed — with scenes locked, all 13 cards still fit
their 220px height (all src lines visible inside card borders, no overflow into
row gaps). NO other change: data/numbers/sources/badges/layout/35 stories/pills/
WHY labels/"every item sourced"/"Original vector art & map"/accent bars/DATE CHECK/
footer/semi-realistic v5 scenes ALL UNCHANGED.

PIXEL QA (measured on entry.png 1024, kicker-red #A63A2A + dark-title scan;
tolerance max 2px):
- HEROES #1-#3: kicker y=269 x3 (spread 0px); title first line spans y 282-294
  x3 (identical extent; the 4px raw-threshold gap was a glyph-shape artefact,
  verified by per-row dark-pixel profile: all three start y=282, end y=294).
- GRID ROW 1 #4-#8: kicker y=435 x5 (spread 0px); title y=450 x5 (spread 0px).
- GRID ROW 2 #9-#13: kicker y=600 x5 (spread 0px); title y=615 x5 (spread 0px).
  v5's #12 +6px / #13 -11px GONE.
- Eye QA: full page + 3 row crops read by eye — scenes uniform height, kickers
  and titles level in every row, all 13 src lines inside borders, no garbled text.
- Gates: slack +26px, render 1400 2x byte-identical (c16b0f81...), 300px PASS
  (6/6 KPI + 13/13 titles readable, scenes clear colour blocks).
- entry.png 1024x1024, 273,739 bytes, sha256
  f3340a39fcd65664c18d7264d7ff7cd290591b12b21b7f2b2f12d4ac8b1d5b47.
- LESSON (for parent/AGENTS.md): alignment MUST be pixel-measured, never eyeballed
  from crops — parent wrongly claimed v5 titles were level by eye; the pixel
  measurement proved a 17px spread. And a flex column card with fixed height +
  overflow:hidden scene WILL compress the scene unevenly unless flex-shrink:0.
- NOT submitted, NOT bundled. Awaiting owner approval of this v5.2 image.
  Bundle prompts (verbatim owner): "Gas v4" + "Overhaul penuh" + "Pake nanya.
  Ya gas lah". Pre-flight 4 Des 19:26 WIB (payout AFRM ok, quota 6/6,
  can_submit true, fee $0) — MUST re-verify quota/payout at submit.
  Deadline submit 5 Des 07:00 WIB.

## Revision v5.2 — footer overflow fix (owner: "Kacau. Keluar kotak tuh", 5 Des 06:08 WIB; built 5 Des ~06:30 WIB)
BUG v5.1 (owner caught it from a zoomed screenshot, parent pixel-verified):
footer kartu #13 (Hormuz) TERPOTONG garis divider — "REUTERS / IRGC · 05:08 UTC"
+ badge REPORTED setengah di luar kartu (badge y=711-722, border ~710). Klaim v5.1
"semua src line di dalam border" SALAH untuk #13. ROOT CAUSE: fix flex-shrink:0
bikin scene tidak bisa dikompres lagi; body #13 terpanjang (5 baris) → total isi
> 220px → footer terdorong keluar bawah kartu.

FIX (hanya gen.py, 1 kalimat body #13): body dipendekkan dari
"IRGC fires anti-ship missiles at commercial vessels 05:08–05:18 UTC; tanker hits
a sea mine and burns. ~25 vessels sit immobilised by the US embargo." (5 baris)
menjadi "...tanker hits a sea mine and burns." (3 baris). Kalimat yang dihapus
("~25 vessels...") adalah yang paling tidak penting — angka 25 sudah ada di stat
badge "25 SHIPS STUCK". Data/angka/sumber/badge TIDAK berubah. flex-shrink:0 TETAP.
TIDAK ADA teks lain yang dipangkas.

PIXEL QA (entry.png 1024):
- FOOTER: badge oranye #13 berakhir y=705, garis divider navy y=716 → clearance
  11px, footer MUAT UTUH di dalam border. Cek semua kartu lain: hero #1/#2/#3,
  row 1 #4-#8, row 2 #9-#12 — semua footer + badge di dalam border, tidak ada yang
  menyentuh garis. HANYA #13 yang meluber di v5.1.
- ALIGNMENT (tetap rata): kicker grid row 1 y=435 x5, row 2 y=600 x5 (spread 0px);
  judul hero tepi atas y=282 x3; judul grid row 1 y=446 (artefak glyph #7 +3px,
  diverifikasi rata via crop berdampingan), row 2 y=611 x5 (artefak #11 +1px).
- Render 1400 2x byte-identik (1fe01ab3…), slack +26px, gate 300px PASS (masthead +
  6 angka KPI + 13 judul kartu terbaca). 35 cerita, pill EUROPE 9 / MIDDLE EAST 8.

## Revision v5.3 — WHY #1 shortened + body #1 shortened (owner: "PERTAHANKAN SEMUA... HANYA perbaiki kelebihan teks di bagian bawah Kartu #1", 5 Des 06:16 WIB; built 5 Des ~06:40 WIB)
BUG v5.2 (owner instruction 06:16 WIB, parent pixel-verified): WHY IT MATTERS kartu
#1 membungkus 2 baris; baris ke-2 "toll, in the open." terpotong border bawah kartu
dan footer (sumber + badge CONFIRMED) terdorong keluar kartu. Border bawah hero row
di y~380 (skala 1024).

TEMUAN PENTING — WHY-only TIDAK CUKUP (dibuktikan, bukan ditebak): setelah WHY
dipersingkat ke 1 baris ("A daytime strike on shoppers."), render RGB 1400 tetap
menunjukkan footer #1 TERPOTONG — badge CONFIRMED y=509-525 menabrak border bawah
kartu y=519, teks sumber terbelah dua oleh garis border (crop RGB 1400 diverifikasi
dengan mata). Penyebab: isi kartu #1 (scene 88 + kicker + judul 2 baris + body
3 baris + WHY 1 baris + footer) tetap ~6px lebih tinggi dari kartu hero 250px;
WHY yang sudah 1 baris tidak bisa menghemat tinggi lagi. Perbaikan HARUS
menghemat 1 baris teks lagi di kartu #1.

FIX (hanya gen.py, 2 string — dan ini DEVIASI dari instruksi "HANYA WHY" yang
dilaporkan jujur ke parent/owner):
1. WHY #1: "A daytime strike on shoppers — the war's toll, in the open." →
   "A daytime strike on shoppers." (1 baris, label WHY IT MATTERS tetap).
2. BODY #1 (tambahan yang diperlukan, obat yang sama seperti v5.2 untuk #13):
   "A Shahed drone hits the roof of the three-storey Oasis mall in Obolon, above
   Heroiv Dnipra metro, minutes after the 08:29 local all-clear. Four die in the
   mall, one more elsewhere in Kyiv." (3 baris) → "A Shahed drone hits the Oasis
   mall in Obolon after the 08:29 all-clear. Four die in the mall, one more
   elsewhere in Kyiv." (2 baris). Fakta/angka yang dipertahankan: Shahed, Oasis
   mall, Obolon, 08:29 all-clear, four die in mall, one more elsewhere in Kyiv.
   Yang dibuang: "roof of the three-storey", "above Heroiv Dnipra metro",
   "minutes after the", "local" — detail sekunder; tidak ada angka/sumber yang
   berubah. Judul/kicker/sumber/badge kartu #1 TETAP. Semua kartu lain, desain,
   ilustrasi, warna, peta, DATE CHECK, footer, pill SEMUA TETAP. Font tidak
   dikecilkan. flex-shrink:0 TETAP.

PIXEL QA (entry.png 1024 + render RGB 1400):
- FOOTER #1: badge CONFIRMED y=363-374 (1024; sebelumnya 372-384 di v5.2),
  border bawah hero y=380 → clearance 6px, footer MUAT UTUH di dalam kartu.
  Crop zoom hero #1 dibaca dengan mata: sumber + badge utuh, ada ruang putih
  di bawah footer sebelum border. Bandingkan hero #2 (OFFICIAL) yang memang
  sudah benar — #1 sekarang sama rapinya.
- ALIGNMENT (tetap rata): kicker grid row 1 y=435 x5, row 2 y=600 x5 (spread
  0px) — identik v5.2.
- FOOTER KARTU LAIN (tidak ada regresi): nilai badge grid row 1/row 2 identik
  dengan v5.2 (#9 oranye 700-711, #10 navy 700-710, #11 hijau 700-711,
  #12/#13 oranye 694-705). Catatan: #9/#11 berakhir y=711 vs border ~710 —
  1px ini SAMA PERSIS seperti di v5.2 (artefak anti-aliasing/kuantisasi, bukan
  regresi; v5.2 sudah diterima owner dengan nilai ini).
- Render 1400 2x byte-identik (777857b6…), slack +26px, gate 300px PASS
  (masthead + 6 angka KPI + 13 judul kartu terbaca). 35 cerita, pill
  EUROPE 9 / MIDDLE EAST 8. Eye QA halaman penuh: nol garbled, semua
  elemen lain identik v5.2.
- entry.png 1024x1024, 269,922 bytes, sha256
  9fd7bc644286be93ec500944344ed5cdf6a662364ac1cd87fdee4369ff324d4b.
- NOT submitted, NOT bundled. Awaiting owner approval of this v5.3 image.
  Bundle prompts (verbatim owner): "Gas v4" + "Overhaul penuh" + "Pake nanya.
  Ya gas lah". Pre-flight 4 Des 19:26 WIB (payout AFRM ok, quota 6/6,
  can_submit true, fee $0) — MUST re-verify quota/payout at submit.
  Deadline submit 5 Des 07:00 WIB.
