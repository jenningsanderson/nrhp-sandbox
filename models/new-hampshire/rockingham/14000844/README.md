---
nrhp_ref: 14000844
name: Bartlett--Cushman House
state: new-hampshire
county: rockingham
city: Stratham
address: 82 Portsmouth Ave.
gers_id: 198e9f07-63cd-4688-b1f8-332550827b1b
overture_version: 2
status: finished
held_reason: null
lon: -70.9171471
lat: 43.012163124
eave_height_m: 7.0
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000844.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000844.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000844
sculpt: sculpt.py
anchor:
  lon: -70.9171471
  lat: 43.012163124
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000d30db9beb4ba51c00ee3248392814540689ce161b5ba51c0461cfc0e8f81454045b52d6fb3ba51c03afeb04a8e81454021246651b3ba51c046eee9ea8e814540ec9d769db2ba51c0701173a48e814540aa0a0dc4b2ba51c017fabbd28d814540b185c54db2ba51c01dd198a48d814540ce119e75b2ba51c088fd54cb8c8145402e5ff29ab2ba51c09521d8028c814540c3c8dcc6b0ba51c0ad7d4b4a8b81454046efaf79b0ba51c0352d0cec8c814540f893e7b0b1ba51c0177085668d8145403a27518ab1ba51c0dbc765378e814540db7a3ce3b1ba51c04636a15a8e8145407cd1c375b1ba51c07acd61ad90814540c27aede3b2ba51c07a85aa3d91814540b02605ccb2ba51c003c5d9be91814540d30db9beb4ba51c00ee3248392814540
  bbox:
  - -70.9173207
  - 43.0120633
  - -70.9170212
  - 43.0122837
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000844 — Bartlett--Cushman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Text+photos in Text PDF: 1827 Federal 2-story 5-bay facade west to Portsmouth Ave, 2 bays deep, clapboard granite foundation, cornerboards/watertable/cornice moldings, hip asphalt roof, 2 interior brick ridge chimneys, 2 c.1850 barrel dormers front slope, center entry 6-panel door sidelights elliptical louvered fan pilasters/entablature, 2/2 sash molded surrounds blinds, N/S shallow hipped vestibules, S c.1850 2-story 3-sided bay, E rear 2-story hip wing narrower + slender chimney.

Mapillary: see evidence above; imagery CC BY-SA 4.0 with creator named where used, otherwise not used / none found.

## Match decision

REJECTED top 07a803a3 score90 point-in-footprint area2004 name 'BMW of Stratham' - wrong identity/oversize commercial footprint at offset UTM point. Reassigned 198e9f07 from state file at NRHP-list coordinate 43.0122,-70.9172 SE corner Portsmouth/Bunker Hill, area250 messy ML outline incl. wing/trees; house extant town-owned per nomination/search. identity_held.
Chosen GERS `198e9f07-63cd-4688-b1f8-332550827b1b` v2, identity: assumptive identity_held: reassigned, messy ML outline.
Anchor = footprint ring vertex-mean (-70.917147100, 43.012163124), never the NRHP point [-70.91895463899994, 43.01060284400006].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis 90° from east, roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, dormers/pinnacles as documented; lettering not modelled.

Heights eave 7.0 m / total 9.9 m from nomination/web form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 14000844 Bartlett--Cushman House
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: South 3-sided bay modelled rectangular and barrel dormers squared; facet bay and curve dormer roofs.
footprintProblem: unsure-match
2-story 5-bay Federal block, hip roof, narrower rear hip wing and two ridge chimneys match text/photos.
Centre door with fan disc, regular 2/2 sash rhythm, shallow vestibules present.
Pale clapboard/dark asphalt/brick chimneys plausible; cornice/watertable bands token.
Assumptive reassignment at listed coordinate with messy ML outline (250 m2); plan broadly fits, identity not fully verified.
