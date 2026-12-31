---
nrhp_ref: '82001722'
name: Grand Canyon North Rim Headquarters
state: arizona
county: coconino
city: Grand Canyon
address: North Rim
gers_id: 710e36a6-0521-4ab0-a3b0-b297ad952625
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06245352
lat: 36.2149605
eave_height_m: 3.3
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001722.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001722.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001722
sculpt: sculpt.py
anchor:
  lon: -112.06245352
  lat: 36.2149605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000047f47c1700045cc0a44396bb851b424089fdaf84ff035cc0a69df584801b4240cbc463f5fd035cc0b8640bf7801b42408abb3088fe035cc0b50aac2d861b424047f47c1700045cc0a44396bb851b4240
  bbox:
  - -112.0625056
  - 36.2148596
  - -112.0623754
  - 36.2150323
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001722 — Grand Canyon North Rim Headquarters

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

North Rim Headquarters complex principal modelled: North Rim Ranger Station, NPS rustic lap-siding gable-roofed building, shingled roof, gable front porch on peeled log posts with log railing, fieldstone fireplace/chimney. Complex has 22 contributing buildings; residences/dormitory/garages not modelled. Text+photo viewed.

## Match decision

Chosen GERS `710e36a6-0521-4ab0-a3b0-b297ad952625` v3, score 85.3, dist 24.7 m,
area 155.1 m², name 'North Rim Ranger Station', sources ['OpenStreetMap'],
evidence ['dist 24.7m', 'polygon-overlap 1.00 of footprint', 'road-name in building name', 'house-number in building name']. complex/identity_held: 22 buildings; named ranger station chosen as principal over point-in small residence footprint.
Anchor = footprint ring vertex-mean (-112.06245352, 36.21496050), never the NRHP point [-112.06234200197905, 36.21465080987299].
Modelled rect 15.6×8.8 m on footprint PCA axes (u at -73.8°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 5, sides 3, floors [(0.9, 2.6)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.5, 0.42, 0.34, 1] / roof [0.38, 0.34, 0.3, 1] / accent [0.6, 0.56, 0.5, 1], texture clapboard — from documented materials, not generic tan.
Heights eave 3.3 m / total 5.4 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

porch attached/solid with thick peeled-log posts, log rails front+sides, steps; roof ridge/overhang reduced so mass no longer dominates; chimney trim; windows narrow dark. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 82001722 Grand Canyon North Rim Headquarters (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 22-building complex represented by chosen ranger-station principal only; identity_held, roof oversize/hip-like vs gable
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Named North Rim Ranger Station chosen over point-in small residence is defensible as principal. Lap-siding palette, gable front porch on posts and fieldstone chimney are present, but porch is thin/screen-like, log railing and peeled-log posts do not read, and roof mass dominates the small building.

## Regression / detail check
Windows regular X panes; porch roof plane slightly detached; chimney evidenced; no dormers/signage invented.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 22-building complex represented by ranger-station principal only, identity_held; roof still oversize hip-like vs gable
footprintProblem: complex

### Critique
Stage-5 attached solid porch with thick peeled-log posts, log rails and steps, reduced ridge/overhang, trim chimney, narrow dark windows. Lap-siding/shingle palette documented and porch reads, but roof mass still dominates as hip-like form, chimney oversize/light, windows X shards, other 21 contributing buildings excluded capping footprint.

### Regression / detail check
No floating elements added vs stage-3; porch attached. Window regularity regular but shard panes; chimney evidenced, no invented dormers/signage.
