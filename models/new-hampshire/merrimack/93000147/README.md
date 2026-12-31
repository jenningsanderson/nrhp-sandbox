---
nrhp_ref: 93000147
name: Pillsbury Memorial Hall
state: new-hampshire
county: merrimack
city: Sutton
address: 93 Main St.
gers_id: 6804edf2-3e57-47ee-953b-69b5b0b260ab
overture_version: 1
status: finished
lon: -71.95316346818181
lat: 43.33412179545454
eave_height_m: 5.9
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000147
sculpt: sculpt.py
anchor:
  lon: -71.95316346818181
  lat: 43.33412179545454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000003cf0d69efefc51c0520548d9c7aa454070e3bb3901fd51c09a8933d0c6aa4540f96aa22a01fd51c05f718280c6aa4540bedc274701fd51c03bf7c374c6aa4540c426327301fd51c0412ac58ec6aa4540e7ce02a301fd51c0bea7cd93c6aa4540e1f725d101fd51c089f02f82c6aa4540ff83fef801fd51c05f43705cc6aa45402315c61602fd51c02a5ec026c6aa4540c30c8d2702fd51c0d0fe51e5c5aa4540ed8b3a2902fd51c024a188a0c5aa45406af2391c02fd51c0a1c26c5dc5aa4540db2049ff01fd51c05aa0dd21c5aa4540530f2ca201fd51c036cafacdc4aa454089844ab700fd51c08679eaecbfaa4540eef0321e00fd51c0f71a272ac0aa4540fae307f8fffc51c01b81785dbfaa4540dd5d6743fefc51c0746a1d0bc0aa454096ae0562fefc51c0141a2dacc0aa454013a2d7fafdfc51c091c547d5c0aa454060afb0e0fefc51c01264a99ac5aa4540f59f353ffefc51c0d60341dbc5aa45403cf0d69efefc51c0520548d9c7aa4540
  bbox:
  - -71.9532569
  - 43.333965
  - -71.9530017
  - 43.3342239
publishable: true
held_reason: null
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 2036db1e-91d2-4ca3-8af1-cdb243a89aed
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000147 — Pillsbury Memorial Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Pillsbury Memorial Hall 1891 Richardsonian Romanesque brick town hall, south side Main St Sutton, rectangular hip-roof slate main block perpendicular street, tall 1-story auditorium + 2-story north end, high granite foundation. Circular 2-story NW tower conical slate roof copper pinnacle, granite string courses/shield, 2 windows first 3 second, broad SW exterior chimney. L porch north+east brick semicircular arches (3 north,1 east), entry arches/steps, cross gable over entry, slate porch roof continuous main hip. North entry double doors sidelights/transom, inscribed blocks (lettering not modelled), 4/4 window. East side entry + seven tall 4/4+transom, west seven tall + chimney through eaves, basement windows, south wooden 1-story shed-roof rear addition. Photo1 east+north viewed.

## Match decision

Confident: score90.0 dist0.0 area370.4m2 complex outline with circular NW tower arc + L porch + rear addition exactly as described; next candidates rejected neighbouring houses. Chosen GERS `6804edf2-3e57-47ee-953b-69b5b0b260ab` v1, score 90.0,
dist 0.0 m, area 370.4 m². Anchor = footprint ring
vertex-mean (-71.95316346818181, 43.33412179545454), never the NRHP point [-71.95315119699995, 43.33409392400006].

## Model / stages / palette / heights

Frame: u ENE at 15.3deg, v NNW; main block u -4.5..9.33 v -15.4..5.3, porch north v5.3..8.29/east u9.33..12.57, tower centre (-3.5,5.2) r2.8, rear addition v-17.6..-15.4.

1. Massing: footprint-rooted main block/roof/tower forms per nomination.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Refinement: cornices/bands/chimneys/steps/porch/tower detail as documented;
   lettering not modelled.

Main eave 5.9m/hip ridge 9.2m/tower cone+pinnacle total 11.8m from photo proportion vs 13.8m main width. Gaps/inference flagged in match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 93000147 Pillsbury Memorial Hall
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Spread the seven east/west tall windows over the full elevations (currently compressed southward) and make porch roofs slate hips continuous with main roof.
footprintProblem: complex
Section 7/photos: Richardsonian Romanesque brick hall, hip-roof slate main block, circular NW tower with conical slate roof/copper pinnacle and granite string courses, L porch with semicircular arches (3 north, 1 east), cross gable over entry, seven tall windows east and west, broad tower chimney and west eave chimney, rear shed addition.
Model captures tower/cone/pinnacle, porch arches, cross gable, chimneys, string courses, foundation and rear addition; silhouette identity is strong.
Window spacing is compressed (text says irregular, but photos spread them fuller), porch roofs are gables not continuous hip, brick renders tan.
Complex footprint outline with tower arc+porch matches description; identity confident.
