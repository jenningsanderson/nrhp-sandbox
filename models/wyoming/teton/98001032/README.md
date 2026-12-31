---
nrhp_ref: '98001032'
name: Jenny Lake Boat Concession Facilities
state: wyoming
county: Teton
city: Moose
address: S end of Jenny Lake
gers_id: 026adf13-e8f4-498d-ac2b-937db18d89f0
status: held
held_reason: judge HELD on identity/completeness gate despite numeric pass bar (mean
  3.5); ships with quality noted, iteration continues
footprint_problem: one-of-several
footprint_evidence: top candidate 026adf13-e8f4-498d-ac2b-937db18d89f0 v2 (21.4 m
  from NRHP point, 100.1 m2, OpenStreetMap + Microsoft ML Buildings, height 3.20 m);
  outline is the cabin rectangle plus the northeast porch protrusion, exactly Reimer's
  Cabin's documented plan; second contributing building (boathouse, NW on the lakeshore)
  has no candidate footprint
lon: -110.7262474
lat: 43.7511919
eave_height_m: 3.2
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001032
sculpt: sculpt.py
anchor:
  lon: -110.7262474
  lat: 43.7511919
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 2
  wkb: 010300000001000000070000004a51781a7aae5bc0636cd73a27e045406eb42d147aae5bc098ef2ab528e04540d24554f27bae5bc0cda6c8c628e04540141ed9017cae5bc0d52df13625e045403ea3be767aae5bc0f374ae2825e04540d967846d7aae5bc0b66a323e27e045404a51781a7aae5bc0636cd73a27e04540
  bbox:
  - -110.7263188
  - 43.751134
  - -110.7262011
  - 43.7512444
publishable: false
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: judge HELD on identity/completeness gate despite numeric pass bar (mean
    3.5); ships with quality noted, iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001032 - Jenny Lake Boat Concession Facilities

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified a447e468127fc346a9677a835cb3222bc74ada29754fc87cba8859b7abb374a9). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 + continuation sheets read; photos viewed)

Text+Photos fetched cache-first to the shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429). Section 7 read, photos viewed (Reimer's Cabin to W/S/NE/SW/SSE/ENE incl. east porch, south gable, metal roof; boathouse interior/exterior). Two contributing buildings. Reimer's Cabin (1937, modelled): one-and-one-half-storey log, ventral saddle notches, split-pole chinking, staggered/flush log ends, dark-brown stain, stone foundation, board-and-batten gable ends with decorative board cuts, metal-panel gable roof, concrete-block chimney with ceramic pot, exposed rafter ends. East front: open shed-roof porch on river-cobble foundation, triple log columns at each porch-roof corner, double-leaf board entry at the north end, 6-by-6 sash; south of porch two 6-by-6 sashes then the screened southeast porch. South: screened-porch entry flanked by screened openings, board steps, centred four-light gable casement. West: two 6-by-6 sashes north, shutters south. North: centred sash + gable casement. Boathouse (ca. 1930): rectangular one-storey log, front gable to the lake, full-width hinged doors, 9-by-9 sashes.

## Match decision / footprintProblem evidence

The outline's rectangle-plus-NE-porch-protrusion is a plan fingerprint for Reimer's Cabin; identity firm for the modelled building. footprintProblem: `one-of-several` (2 contributing buildings, matched cabin modelled, boathouse flagged unmodelled -- no footprint candidate for it). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: stone foundation, log rectangle, steep metal-panel gable, shed-roof east porch on triple log columns over cobble base, block chimney + ceramic pot. 2 Openings/features: porch entry/sash, east sashes, screened SE porch, south entry/steps/gable casement, west sashes/shutters, north sash/casement. 3 Materials: log coursing, staggered corner log ends, rafter ends, board-and-batten gable strips, porch rail. Render (NE, porch + north gable) viewed: steep metal roof, porch and log walls read against the photos. 4 Judge gate: mean 3.20 held (see JUDGE.md). 5 Fix (judge 3.20, one-of-several): east porch opened — solid rail panel removed, triple log columns at each porch-roof corner explicit with porch/side beams, cobble-base relief, tongue-and-groove floor; double-leaf board entry with upper light and porch/east/west/north 6-by-6 sashes as 3×4 grids; screened SE porch reframed as framed screen distinct from open porch; gable ends vertical board-and-batten (batten relief, decorative dropped boards); rafter ends kept off porch roof. Boathouse still unmodelled — no footprint, none invented; FOOTPRINTS/anchor unchanged.

## Palette / heights

Dark-brown logs, grey metal roof, pale stone foundation, dark sash. Eave 3.2 m from Overture height; ridge 6.3 m estimated from photos.

## Gaps / unmodelled complex members

Boathouse unmodelled (no footprint); dock/footbridge and employee cabins are excluded/non-contributing and unmodelled. No Mapillary needed.

## Judge reviews

# 98001032 — Jenny Lake Boat Concession Facilities — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 and photos in the Wyoming NPS cache, and compared
`render.png` (NE, porch + north gable) against them. Modelled component:
Reimer's Cabin only.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`a447e468127fc346a9677a835cb3222bc74ada29754fc87cba8859b7abb374a9`, both).
footprintProblem: `one-of-several` — cabin rectangle-plus-NE-porch outline is
a firm plan fingerprint, but the second contributing building (boathouse) is
unmodelled with no footprint. **A partial complex cannot pass on the modelled
component alone, regardless of scores.**

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.20** |

**Verdict: FAIL / HELD (partial) — boathouse missing and below pass bar
(mean ≥3.5, no category <3, footprint ≥3); ship with quality noted, iterate
(stage 5+) and model/flag the boathouse before any pass.**

## Evidence / largest fixes

1. **East porch identity lost (largest fix).** Section 7/photos: open
   shed-roof porch on river-cobble foundation, triple log columns at each
   porch-roof corner, double-leaf board entry at the north end, 6-by-6 sash.
   The render shows a dark void and an enclosed boarded volume dominating the
   front; triple columns and open porch do not read. Open the porch, make the
   triple columns explicit, separate it from the screened SE porch.
2. **Gable ends wrong material read.** Documented board-and-batten gable ends
   with decorative board cuts; the render's north gable reads as horizontal
   log coursing with a small casement. Apply vertical board/batten relief.
3. Massing otherwise strong: steep metal-panel gable, dark log walls,
   staggered corner log ends, concrete-block chimney with ceramic pot and
   stone foundation all match photos. East sashes south of the porch and the
   screened SE porch are placed; south/west/north rhythms need re-renders to
   verify shutters and gable casements.
4. Boathouse (front gable to lake, full-width hinged doors, 9-by-9 sashes)
   remains the completeness gap; dock/footbridge exclusion is correct.

---

## Independent Stage-5 Re-judge (2026-12-31)

Independent critical judge (did not sculpt). Read `SKILL.md`, README, prior
JUDGE, NPS cache text/photos, and `render.png` (NE porch/north gable).
Modelled component: Reimer's Cabin only. Verified `candidate.gltf` ==
`rounds/stage-5.gltf` (sha256
`2c23612a98daebc4e6dc56c1092c80c0703c878604b96a391e6ad60d584aa411`).
footprintProblem: `one-of-several` — boathouse unmodelled, no footprint.
**Partial gate: cannot PASS on the modelled component alone.**

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.50** |

**Verdict: HELD (partial) — component meets the numeric bar (mean ≥3.5, no
category <3, footprint ≥3) but the contributing boathouse is missing; ship
with quality noted, model/flag boathouse before any pass.**

Regression/detail: no regression; the stage-5 porch fix works — open shed
porch, clustered triple log columns, cobble-base relief and floor now read,
and vertical board-and-batten gable with dropped boards replaces the log-read
gable. Steep metal roof, staggered log ends, block chimney with pot match
photos. Remaining: roof/porch-roof planes are flat grey with the porch roof
merging into the main slope, screened SE porch still reads as lattice at the
left edge, and east double-leaf entry/sashes are partly shadowed behind
columns; south/west shutter and casement rhythms unverified in this view.
