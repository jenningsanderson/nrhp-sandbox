---
nrhp_ref: 98001548
name: Meriden Town Hall
state: new-hampshire
county: sullivan
city: Plainfield
address: 110 Main St.
gers_id: 161cd7d3-04a1-4275-937a-a052e0a851f3
overture_version: 2
status: finished
lon: -72.260875475
lat: 43.548344475
eave_height_m: 7.1
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001548.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001548.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001548
sculpt: sculpt.py
anchor:
  lon: -72.260875475
  lat: 43.548344475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000041ed5cbdaf1052c09f7994a531c64540580f4efab11052c0bcce86fc33c64540e51c86a0b41052c0d037b3a72ec64540995a0064b21052c049a297512cc6454041ed5cbdaf1052c09f7994a531c64540
  bbox:
  - -72.2610246
  - 43.5482275
  - -72.2607263
  - 43.5484615
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 4d17e135-4633-441e-bf0f-b07bff78a4bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001548 — Meriden Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held pending independent judge; no judge scores claimed.

## Evidence (Section 7 read; all 3 nomination photos viewed)

1895 Colonial Revival two-story frame building, three bays by five,
clapboard-sheathed, 42×72 ft rectangular plan, brick foundation, slate
hip roof, two interior brick chimneys near the front (southwest)
elevation. Symmetrical front dominated by a wide one-bay central 1901
entry porch (peaked roof, clapboard gable, plain side balustrades, short
stairs) sheltering recessed double-leaf doors; two ground-floor and three
upper 2/2 double-hung sash with molded heads and louvered blinds.
Northwest side: four tall 6/6 sash evenly spaced centrally, plus a 2/2
pair (ground and upper) adjacent to the front corner. Southeast side
matched the northwest until 1995, when the lower 2/2 became an accessible
door (Photo 3 also shows notice board and rear vent). White walls, dark
blinds. Rear elevation is not photographed and is left plain. The rear
12×16 ft ell (1896 woodshed / 1908 machine shed, later police) lies
outside the Overture footprint and is not modelled; the documented porch
projects beyond the footprint front.

## Match decision

Confident. Chosen GERS `161cd7d3-04a1-4275-937a-a052e0a851f3` v2, named
"Plainfield Town Hall" in Overture, score 47.3 (margin >32 over next),
dist 8.9 m, area 300.3 m², outline 13.55×22.22 m against the nomination's
42×72 ft (12.8×21.9 m). Remaining candidates are 25–296 m away, unnamed
ML outlines or Kimball Union dormitories (Densmore/Bryant Halls); none
reassigned. Anchor = footprint ring vertex-mean
(-72.260875475, 43.548344475), never the NRHP point
(-72.260937603, 43.548155722).

## Model / stages / palette / heights

Frame: u 13.55 m at 144.4° (+u = northwest side), v 22.22 m, front
(southwest) facade at +v.

1. Massing: footprint-rooted main block, slate hip roof (inset 5.2 m),
   porch deck and peaked porch roof, two brick chimneys near front.
2. Openings/features: front 3 upper + 2 ground 2/2 sash with louvered
   blinds and central double door; four tall 6/6 sash per side; NW
   front-corner 2/2 pair with blinds; SE upper 2/2 over accessible door.
3. Refinement: brick foundation band, boxed cornice, molded front window
   heads, porch columns/entablature/balustrades/stairs, SE stoop, notice
   board and vent. Flag/lettering not modelled.

Palette: white clapboard, grey slate roof, dark green-black blinds/doors.
Heights eave 7.1 m / total 10.3 m from two-story form and photo
proportion; Overture height 5.77 m rejected as too low for the documented
two stories with tall side sash. Mapillary not used — NPS text and photos
were sufficient.

## Judge reviews

# Judge review — 98001548 Meriden Town Hall
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Rear 12x16 ft ell outside the footprint is omitted (documented); add it only if footprint is extended.
footprintProblem: none

42x72 ft two-storey clapboard block, slate hip roof, two front chimneys and wide one-bay entry porch with peaked roof, columns, balustrades and stairs match photos.
Front three-over-two sash with louvered blinds and molded heads; side four tall 6/6 plus front-corner pair and SE accessible door/notice board present.
White walls, dark blinds, brick foundation band correct; rear elevation plain as documented (unphotographed).
Named footprint dimensions match nomination closely; confident match.
