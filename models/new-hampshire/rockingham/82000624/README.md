---
nrhp_ref: 82000624
name: Reuben Lamprey Homestead
state: new-hampshire
county: rockingham
city: Hampton
address: 416 Winnacunnet Rd.
gers_id: 7ab00116-983c-4dbc-a584-ae79517f42f2
overture_version: 4
status: finished
held_reason: null
lon: -70.81230647
lat: 42.93099532
eave_height_m: 6.1
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000624
sculpt: sculpt.py
anchor:
  lon: -70.81230647
  lat: 42.93099532
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ae4f94dffdb351c02c674a462977454054ed8964feb351c09dda745f29774540541b9c88feb351c092a8bcc2277745402ced79a3fbb351c07baea53627774540144f875ffbb351c09deee1372a774540f68e64a0fcb351c00e901e752a774540311ddf83fcb351c0796eebb82b7745405b295f2bfcb351c0d87624a82b7745402c3295d9fbb351c0c4e51d4c2f7745406dd6cf51fdb351c09ac294922f774540ae4f94dffdb351c02c674a4629774540
  bbox:
  - -70.8124105
  - 42.9308842
  - -70.8122176
  - 42.9311393
publishable: true
footprint_problem: none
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

# 82000624 — Reuben Lamprey Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; identity assumptive (nearest; barn rejected). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Center-chimney five-bay 2.5-story clapboard colonial house, south facade 6/6 sash, centre eight-panel door sidelights/transom/entablature, east/west gable ends two windows/floor + attic pair, west one-story columned porch (1920s), 1925 two-story north ell connecting shingled one-story wood shed/garage, asphalt roofs; barn 50x90ft rear/east is separate. Photo 1 + caption viewed (south facade, barn right/rear).

## Match decision

Chosen 7ab00116 v4 score33.2 dist6.8m area248.6: south main block + north ell/shed strip matches description - assumptive flagged. REJECTED c2660932 226.6m2 dist16.3 east rectangle = barn (rear/east, NE-SW axis), wrong building for house model.
Anchor = footprint ring vertex-mean (-70.8123065, 42.9309953), never the NRHP point
(-70.81217802299994, 42.93103046600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination/photos (u at -7.3°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/vents as documented; lettering not modelled.

Eave 6.1m/total 9.2m 2.5 stories from photo; Overture height 5.41m below eave, not used. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82000624 Reuben Lamprey Homestead
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Differentiate the shingled wood-shed/garage and make the west columned porch read as in the west photo.
footprintProblem: none
Centre-chimney five-bay 2.5-story main block, two-story north ell and one-story shed/garage chain match the nomination; barn correctly excluded.
South 6/6 rhythm, centre door with entablature, end windows and east attic pair are regular.
West porch, door surround and garage door are present but simplified; shed should be shingled, not clapboard-white.
Match is assumptive but size/plan convergence (south block + north strip) is convincing.
