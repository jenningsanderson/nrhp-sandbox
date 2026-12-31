---
nrhp_ref: '78001706'
name: U.S. Indian Industrial School
state: nebraska
county: nance
city: Genoa
address: NE 22
gers_id: 1accc957-cd25-425a-8a26-9a2f37826e7c
overture_version: 2
status: held
held_reason: 'complex: only Shop Building/museum modeled of 18 contributing'
lon: -97.7241206
lat: 41.44954835
eave_height_m: 6.9
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001706
sculpt: sculpt.py
anchor:
  lon: -97.7241206
  lat: 41.44954835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c921e2e6546e58c0ac63a6fe8bb94440ef2c8bd35a6e58c0946357ff8cb94440488cf9145b6e58c0d7d41e9b89b9444022815028556e58c0f0d46d9a88b94440c921e2e6546e58c0ac63a6fe8bb94440
  bbox:
  - -97.7243092
  - 41.4494813
  - -97.723932
  - 41.4496154
publishable: false
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'complex: only Shop Building/museum modeled of 18 contributing'
  sculptor_agent: 27192706-1b02-41a3-a18a-6f9c2ca7877e
  judge_agent: cefcbb11-543d-42ab-805c-49ebe6b5e895
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001706 — U.S. Indian Industrial School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Complex of 18 contributing buildings; modeled building is the named Genoa Indian Industrial School Museum / Shop Building (1907, eastern half 1911 addition): two-story brick, metal-shingled roof, 34x90ft, symmetrical original plan, double end chimneys plus two on addition gable (six total), door centered on south facade flanked by wagon doors, stone sills, red brick painted/stained cream on south/east/west. Photo 1 (Shop Building, view NE) viewed; other campus buildings not modeled.

## Match decision

Chosen GERS `1accc957-cd25-425a-8a26-9a2f37826e7c` v2, score 41.1, dist 227.3 m,
area 351.6 m², sources OpenStreetMap, Microsoft ML Buildings. score 41.1, polygon-overlap 0.73, name-sim 0.77 'Genoa Indian Industrial School Museum', area 351.6m2, ~30x11m vs documented 27.4x10.4m. Dist 227m is to NRHP campus point, not building. Complex: only this matched building sculpted, remaining contributing buildings flagged unmodeled.
Anchor = footprint ring vertex-mean (-97.72412060, 41.44954835), never the NRHP point
(-97.72144343421397, 41.45041234616004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -6.5°,
   model rect u -15.1..15.1, v -5.6..5.6 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Palette wall [0.82, 0.74, 0.62, 1], roof [0.3, 0.29, 0.28, 1], accent [0.9, 0.88, 0.82, 1], texture brick.
Heights eave 6.9 m / total 9.4 m. Eave 6.9m/total 9.4m from two-story form and photo proportion; Overture height 4.69m rejected as too low for two stories.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 78001706 U.S. Indian Industrial School (Shop Building)

Scores: 4/4/3.5/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Only the Shop Building/museum of the 18-contributing-building complex is modeled, and at 30.2x11.2 m it is longer than the documented 34x90 ft (10.4x27.4 m).
footprintProblem: one-of-several

Independent judge (did not sculpt). Evidence: nomination description (Shop Building item 1) and Photo 1 in cache-ne1-2; render of candidate.gltf. Verdict is for the modeled Shop Building, not the whole campus.

Critique: Massing/roof 4 — long two-story gabled brick block matches Photo 1. Openings/bays 4 — south wagon doors flanked by pedestrian doors, regular nine-window upper south rhythm, and plainer north/end windows match photo/text; stone sills are not individually read. Features 3.5 — six chimneys are present as documented in total, but their placement is spread along the roof rather than clearly double end chimneys plus two on the 1911 addition gable, and they stand tall. Materials/color 4 — cream-painted/stained brick and dark metal-shingled roof fit text/photo. Footprint fit 3 — name-similar museum footprint, polygon overlap and area converge, but it is one of several contributing buildings and the modeled length overshoots the documented dimension.

Regression/detail check: Bay rhythm is regular, no dormers/signage/statue invented; chimney count is evidence-based even if placement needs tightening. Remaining campus buildings must stay flagged unmodeled.
