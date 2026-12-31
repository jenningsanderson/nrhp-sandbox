---
nrhp_ref: 73000167
name: Beck, Samuel, House
state: new-hampshire
county: rockingham
city: Portsmouth
address: The Hill
gers_id: d1919438-d019-4adb-b886-42d2ce688cdb
overture_version: 2
status: finished
lon: -70.76014175
lat: 43.078369025
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000167
sculpt: sculpt.py
anchor:
  lon: -70.76014175
  lat: 43.078369025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001b02918fa7b051c026bdb909088a4540dae78c83a6b051c003bffc04068a4540644799c3a4b051c00848eaf3078a4540a5619dcfa5b051c0bf057ef9098a45401b02918fa7b051c026bdb909088a4540
  bbox:
  - -70.7602271
  - 43.0783087
  - -70.7600564
  - 43.0784294
publishable: true
held_reason: null
footprint_problem: fragment
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000167 — Beck, Samuel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Evidence: NPS Text Section 7 + Photos viewed. Rectangular central-chimney 2-story house, single room deep, symmetrical fenestration, early Federal doorway arched fanlight with applied columns/pediment, asbestos siding over frame (photo: light shingle-like siding), added rear ell noted (not in footprint). Photo: front facing easterly, 5-bay front door center-right of center pair, 2 windows each side both floors, gable roof ridge parallel to front, central brick chimney, gable-end attic window.

## Match decision

MATCH confident: point-in-footprint score90 dist0 area92.1m2 10.9x8.6m; nearest other 10m rejected as neighbor. Chosen GERS `d1919438-d019-4adb-b886-42d2ce688cdb` v2, score 90.0, dist 0.0 m, area 92.1 m².
Anchor = footprint ring vertex-mean (-70.76014175, 43.078369025), never the NRHP point [-70.76019521699999, 43.07838194400006].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination and photo.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, portico/steps/pilasters as documented; lettering not modelled.
5. Fix round addressing judge's largest discrepancy: front rhythm rebuilt per photo: tight window pairs flanking door right of center with tall window above door (doorway/steps shifted with door), gable ends one window per story + attic, chimney/foundation brick-red sandstone. Rear ell remains outside footprint (fragment). Awaiting re-judge.

Eave 5.6/total 8.0m from 2-story form + photo proportion; Overture height 5.42m corroborates eave. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 73000167 Beck, Samuel, House
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 4/2/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Fix front rhythm to tight window pairs flanking an offset door with tall upper center window, per photo
footprintProblem: fragment
Rectangular 2-story central-chimney block exactly fills the confident point-in-footprint match; gable ridge parallel to front.
Front is regularized symmetric with center door and no upper center window; photo shows tight pairs, door right of center, tall window above door.
Gable ends get two windows on one floor only, asymmetric; photo end has one window per story plus attic window.
Federal arched-fanlight doorway with columns/pediment is present as slab+columns; red sandstone foundation/steps are a dark band.
Asbestos siding tone is plausible; chimney should be brick. Rear ell is documented but outside footprint, hence fragment.

## Re-judge after stage 5
Re-judge scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Documented rear ell is outside the footprint and unmodeled; doorway fanlight is not differentiated from the arched door
footprintProblem: fragment
Front rhythm now matches the photo — tight window pairs flanking a door right of center with a tall window above it — and gable ends have one window per story plus attic, with brick chimney and red sandstone foundation.
Improvement vs prior mean 3.20; regression check clean — the asymmetric front is evidenced, not irregular complexity, and openings stay aligned.
Exact point-in-footprint fit stays 4, capped only by the missing rear ell (fragment).
