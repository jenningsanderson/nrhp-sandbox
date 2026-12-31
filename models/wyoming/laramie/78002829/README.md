---
nrhp_ref: '78002829'
name: Van Tassell Carriage Barn
state: wyoming
county: Laramie
city: Cheyenne
address: 1010 E. 16th St.
gers_id: 62222fd9-27d9-4ab1-8f18-d40904766c5c
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate 62222fd9-27d9-4ab1-8f18-d40904766c5c v3 named Cheyenne
  Artists Guild, the occupant per the nomination (OpenStreetMap+Microsoft ML Buildings,
  182.9 m2, height 5.64 m, score 33.1, 6.9 m from NRHP point, next candidate 290 m
  away); outline 15.8x11.7 m vs documented 55x38 ft (16.8x11.6 m), width exact and
  length about 1 m short, modelled to the outline
lon: -104.8037241
lat: 41.1380873
eave_height_m: 3.7
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002829
sculpt: sculpt.py
anchor:
  lon: -104.8037241
  lat: 41.1380873
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 3
  wkb: 0103000000010000000600000039e0a9366e335ac0787fbc57ad9144404f75c8cd70335ac0f93dfbdbaf9144401f78c60872335ac019ed4cfcac914440c691bd9470335ac08461c092ab91444008e3a7716f335ac0972e0e78aa91444039e0a9366e335ac0787fbc57ad914440
  bbox:
  - -104.8038351
  - 41.1380148
  - -104.8036019
  - 41.1381793
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002829 - Van Tassell Carriage Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 5, sha256-verified (stage-5 note below)). Rendered with `pipeline/manual/render_fit.py` (render.png, south+east; render-west.png, south+west with fire escape) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 and continuation sheet read, photos viewed (main/south face looking N, west+south faces looking E, east+north faces looking W; interiors not modelled). Frame two-story rectangular carriage barn c.1886, approx 55x38 ft, moved c.1960 to Holliday Park minus its spired cupola and turned so the main entrance faces south. Hip roof of wooden shingles painted red, cross gables on west and north ends, dormers on east and south; west gable porthole with hoist beam above and French doors below opening to a wooden fire escape; north gable lunette; low east dormer with three sliding-sash windows replacing haymow doors; prominent south dormer with three small windows and hoist beam above; eight square windows below the roofline on east and south faces, two French-door sets south, single east door with bracketed hood, recessed main entrance. White painted wooden shingles except the unpainted shake south face, which covers two windows.

## Match decision / footprintProblem evidence

Score 33.1 is just under the usual 34 bar, but identity is firm: candidate is named for the Cheyenne Artists Guild occupant named in the nomination, sits 6.9 m from the NRHP point in Holliday Park with the next candidate 290 m away, and its 15.8x11.7 m outline matches the documented 55x38 ft in width exactly (length about 1 m short; modelled to the outline, shortfall recorded). footprintProblem: none. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: rectangular barn to the outline, big red hip roof, west and north cross gables, south and east dormers, dark shake south face; removed cupola deliberately not modelled. 2 Openings/features: recessed double-door entrance, south French doors, square windows below the eaves, dormer trios, west porthole and French doors with fire-escape platform/rails/stairs, north lunette, hooded east door. 3 Materials: shingle coursing, corner/eave trim, foundation band, hoist beams west and south, bracketed east hood, entry surround. Renders viewed: red hip roof, dormers, dark south shakes and west fire escape read against the nomination photos.

## Palette / heights

White painted shingle walls (clapboard texture), red wooden-shingle roof, dark brown unpainted south shakes/glazing accent, pale trim. Eave 3.7 m, hip ridge 8.4 m from photos; Overture height 5.64 m sits between.

## Gaps / unmodelled complex members

Cupola deliberately unmodelled (removed before the c.1960 move; nomination-era building lacks it). Two south windows covered by shakes deliberately omitted. Chain-link fence is a site feature, not modelled. No Mapillary needed; NPS photos sufficient.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 HELD review (mean 3.30, footprintProblem
none), judged `rounds/stage-1..3.gltf` and `JUDGE.md` preserved
byte-for-byte; the script now builds only the stage-5 candidate.
FOOTPRINTS and anchor unchanged; removed cupola still not modelled.

- West fire escape rebuilt as a connected wooden stair as
  photographed: landing at the French doors with rails and support
  posts, steep flight descending south with solid stringers, treads,
  inclined top/mid rails and balusters both sides; porthole and
  hoist beam legible above it.
- Dormers shingled pale like the walls with coursing bands; east
  dormer lowered to its low sloping form with three sliding-sash
  windows, south dormer narrower with red gable cap, three small
  windows and a legible hoist beam above them.
- South openings differentiated: recessed main entrance as a
  shake-covered recess (deep jambs/lintel, doors set back, step)
  vs two flush glazed French-door sets. Eight square windows below
  the roofline restored as a regular rhythm, four south + four east;
  the two shake-covered south windows stay omitted.
- White painted shingles warmed/brightened; rectangular first-level
  vs finer curved upper shingle coursing suggested by band spacing;
  red roof and dark (no longer near-black) south shakes kept distinct.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`8c0ba8dbb820db1ad3ccbb8c6821840cab9fcb4fc25c4424fe30a7ce4fca0ee8`,
1,948 triangles); clean rerun reproduces it. `render.png` (az 90,
south+east) and `render-west.png` (az 180, west+south) viewed
against the nomination photos: fire-escape diagonal, dormers, dark
shake south face and recessed entrance read as photographed. Status
remains held pending independent re-judge; front matter above is
the stage-3 record for the coordinator to update.

## Judge reviews

# Judge review — 78002829 Van Tassell Carriage Barn

Independent stage-3 judge: a separate agent who did not sculpt this model, judging very critically per repo SKILL.md against nomination Section 7 + photos (shared NPS cache) and render.png/render-west.png. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. HELD ships with quality noted; it is not withheld. Verified candidate.gltf is byte-identical to rounds/stage-3.gltf (md5 fe6897dbd6c83e4b2f267b97cdb803a4).

## Scores (0-5)
- Massing/roof: 3.5
- Openings/bays: 3.0
- Features: 3.0
- Materials/color: 3.0
- Footprint fit: 4.0
- **Mean: 3.30**
- **Verdict: HELD**
- **footprintProblem: none**

## Identity / footprint
Identity firm despite score 33.1: footprint named Cheyenne Artists Guild (the nomination occupant), 6.9 m from NRHP point in Holliday Park, next candidate 290 m away, outline 15.8x11.7 m vs documented 55x38 ft (16.8x11.6 m) — width exact, length ~1 m short and modelled to outline. That shortfall is recorded and does not make a footprintProblem. Anchor unverified.

## Evidence checked
Section 7: frame two-story rectangular carriage barn c.1886, moved c.1960 minus its spired cupola, main entrance south; hip roof of red-painted wooden shingles, cross gables west and north, dormers east and south; west gable porthole with hoist beam above and French doors below to a wooden fire escape; north lunette; low east dormer with three sliding-sash windows; prominent south dormer with three small windows and hoist beam above; eight square windows below the roofline on east and south faces, two French-door sets south, single east door with bracketed hood, recessed main entrance; white painted wooden shingles except unpainted shake south face covering two windows. Photos: main/south face, west+south, east+north.

Render credits: red hip roof, south/east dormers, dark shake south face, white/grey other faces, west fire escape, cupola correctly absent, covered south windows correctly omitted.

## Largest discrepancy
The west fire escape reads as floating horizontal treads with no legible stringer, landing or rails, and the dormers read as grey boxes punched through the red roof (east dormer especially) rather than shingled dormers integrated into the hip; the south face shows three similar door pairs against a near-black flat shake wall, blurring the recessed main entrance vs the two French-door sets and the eight-square-window rhythm. Silhouette is recognisable, surface/opening evidence is not yet at bar.

## Stage-5 fixes
1. Rebuild west fire escape as a connected stair: stringers, landing at French doors, rails; keep porthole + hoist beam legible above it.
2. Shingle dormer cheeks/fronts to match walls/roof, lower the east dormer to its low sloping form with three sliding-sash windows, and make south dormer hoist beam read above its three small windows.
3. Differentiate south openings: recessed main entrance (shake-covered recess) vs two French-door sets; restore regular eight square windows east+south below eaves without uncovering the two shake-covered windows.
4. Warm/brighten white painted shingles (render grey) and add shingle coursing contrast between rectangular first-level and curved upper shingles; keep red roof and dark south shakes distinct.

Judge wrote JUDGE.md only; sculpt.py/README/index untouched.

---

## Independent stage-5 re-judge (2026-12-31)

Independent judge (session b69e1ac4-1bfc-48bb-a592-915f8a82cf28); did not sculpt or fix this model. Read repo SKILL.md/README, building README/JUDGE, nomination Section 7 and photos in the shared NPS cache, and viewed render.png/render-west.png against them. Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (sha256 8c0ba8dbb820db1ad3ccbb8c6821840cab9fcb4fc25c4424fe30a7ce4fca0ee8). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

### Scores (0-5)
- Massing/roof: 3.5 — red hip roof, west/north cross gables, south/east dormers, removed cupola correctly absent; east dormer still reads as a low wedge/box in render.png.
- Openings/bays: 3.5 — regular eight square windows south+east below eaves, two shake-covered south windows correctly omitted, recessed shake-covered main entrance now differentiated from the two flush French-door sets; south face still dark/flat.
- Features: 3.5 — west fire escape now a connected stair with stringers, landing, rails and posts to the French doors, porthole and hoist beams legible, shingled dormers; stair posts/landing still slightly dangling in render-west.png.
- Materials/color: 3.0 — red roof, dark south shakes and warmed white shingles distinct, but coursing bands render as heavy grey horizontal striping vs the subtle white shingles in photos.
- Footprint fit: 4.0 — named Cheyenne Artists Guild footprint, 15.8x11.7 m vs documented 55x38 ft (width exact, length ~1 m short, modelled to outline, recorded). Anchor unverified.
- **Mean: 3.50**
- **Verdict: PASS** — borderline, exactly at the bar (mean >= 3.5, no category < 3, footprint >= 3), up from stage-3 3.30.
- **footprintProblem: none**

### Regression/detail pass
No regression: square windows stay regular, no irregular/overlapping openings, cupola not reintroduced, covered windows not uncovered. Largest remaining discrepancy is material striping and the boxy east dormer, neither below category bar.

### Optional further fixes
Soften shingle coursing contrast, integrate east dormer cheeks/roof into the hip, and add shake texture relief to the south face.

Judge appended JUDGE.md only; sculpt.py/README/index untouched.
