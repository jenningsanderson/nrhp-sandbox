---
nrhp_ref: '90001196'
name: Ladora Savings Bank
state: iowa
county: Iowa
city: Ladora
address: 811 Pacific St.
gers_id: 40f69f4a-91c6-4796-9e82-adbf35bb2bc6
status: held
footprint_problem: too-small
held_reason: "independent re-judge (post-finalize candidate) mean 3.30 below pass bar / footprint fit 2.5; largest: footprint 9.1 m wide vs nomination 35x55 ft (10.7x16.8 m), model (incl. west annex) necessarily extends beyond it"
lon: -92.18392703
lat: 41.75492215
eave_height_m: 8.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001196
quality:
  verdict: HELD
  score: 3.30
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-small
  held_reason: "independent re-judge (post-finalize candidate) mean 3.30 below pass bar / footprint fit 2.5; largest: footprint 9.1 m wide vs nomination 35x55 ft (10.7x16.8 m), model (incl. west annex) necessarily extends beyond it"
  review_status: "independent re-judge (did not sculpt/fix), post-finalize candidate, 2027-01-01"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.18392703
  lat: 41.75492215
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000500000000ae64c7c60b57c05310f230a3e044400ca4d5dac50b57c0b558e59d9ee04440c59e8724c40b57c0553607639fe04440ef48ab10c50b57c0f4ed13f6a3e0444000ae64c7c60b57c05310f230a3e04440
  bbox:
  - -92.18402099609375
  - 41.75483703613281
  - -92.18384552001953
  - 41.7550048828125
publishable: false
---

# 90001196 - Ladora Savings Bank

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (same-agent review
fix round). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photos. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD** pending independent judge (same-agent second pass mean
3.20, not an independent verdict). Nomination Text+Photos PDFs
digitized, read/viewed (cache-first in iowa nps-cache, paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1920 Classical Revival, two-story 35x55 ft (10.7x16.8 m) full basement, north side of Pacific St (front south), buff brick with limestone trim, Greek-temple/strong-box form, distyle-in-antis entry: two fluted Doric columns flanked by oversized brick corner pilasters, limestone frieze with guttae/triglyphs, flat concrete roof behind parapet, chimney and side entrance on west side, steel sash. Photos: front with columns/central tall window, front+side (5 upper side windows, lower side windows), side detail.

## Match decision / footprintProblem

Footprint rotated rectangle 9.1x16.1 m vs nomination 10.7x16.8 m: width short, axis/front south converge; modelled inside footprint width. footprintProblem: too-small. Anchor = footprint ring vertex-mean
(-92.18392703, 41.75492215), unverified; placement never
uses the NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date/emblem ticks, foundation.
5. Fix round after same-agent second-pass review vs photos: Parapet lowered, entry platform, pilaster strips.

## Palette / heights

Wall [0.8, 0.7, 0.54, 1], roof [0.42, 0.4, 0.36, 1], accent [0.26, 0.34, 0.4, 1], texture
brick. Eave 8.6 m, total 9.5 m (nomination
dimensions where given, else photo proportion).

## Gaps

- Largest discrepancy (same-agent): Footprint width 9.1 m vs nomination 10.7 m; parapet fence-like in render.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Independent judge not yet run: status remains **HELD**, scores above are
  same-agent and must not be read as independent.

## Same-agent second pass (2026-12-31, sculptor - NOT independent)

Scores: massing/roof 3.5, openings/bays 3.0, features
3.5, materials/color 3.5, footprint fit 2.5; mean
3.20. Verdict **HELD** pending independent judge.
footprint_problem: too-small. Largest discrepancy: Footprint width 9.1 m vs nomination 10.7 m; parapet fence-like in render. Stage-5 fix:
Parapet lowered, entry platform, pilaster strips. Regression/detail check: regular windows/bay rhythm retained, no
bowtie/X openings, silhouette details checked against nomination text +
NPS photos. Full text in `JUDGE.md`. Candidate sha256 at README write:
`d4f5546f72711c63c36e7326474275664f4f5d460441e8a526030b15b8e4207e`.

## Independent Re-Judge — post-finalize candidate

Independent judge (did not sculpt/fix this building), 2027-01-01. Wave-3
finalize found sculpt.py edited after the last judged stage; this re-judge
scores the current candidate only. Candidate verification: candidate.gltf
md5 b83556d591c1ea8986dcc3e385b5ab99 (rounds/stage-7.gltf) — identical to the last saved rounds stage. render.png was stale (2027-01-01 02:55 UTC, before sculpt.py 02:59 UTC); rendered fresh in-dir from candidate.gltf with pipeline/render_gltf_png.py and viewed.
Evidence: NPS nomination text+photos cache-first in iowa-2026-12-31/nps-cache (90001196-text.pdf/-photos.pdf, no fetch); Section 7 read (35x55 ft, buff brick, limestone trim, distyle-in-antis Doric columns, oversized corner pilasters, frieze guttae/triglyphs) and photo p.1 viewed (annex + raised parapet panel confirmed). README/sculpt.py read. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 3.5
- footprint fit: 2.5
- mean: 3.30
- verdict: HELD
- footprint_problem: too-small

Largest discrepancy: Footprint fit: Overture footprint 9.1x16.1 m vs nomination 35x55 ft (10.7x16.8 m) — too-small; the correctly modelled west side-entrance annex and entry necessarily extend beyond it, so the model cannot pass until the footprint is redrawn/rematched.

Regression/detail pass: Stage-7 vs judged stage 5: parapet now solid limestone boxes with cap and raised central front panel (fence/triangulated read gone), corner pilasters plain brick with trim base/capital (triangular face gone), west annex modelled; distyle Doric columns, central tall window, five upper side windows regular, frieze/inscription ticks present, no bowtie openings.

Fix next round: Coordinator/mapping: redraw footprint to nomination width (footprint_problem: too-small); model itself needs no geometry fix for this defect. Then independent re-judge. Ship everything with quality noted; iterate up
to 10 rounds while improving.
