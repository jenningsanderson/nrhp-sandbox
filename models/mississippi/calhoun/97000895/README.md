---
nrhp_ref: '97000895'
name: New Liberty School
state: mississippi
county: calhoun
city: Vardaman
address: Jct. of Co. Rd. 428, and Co. Rd. 427
gers_id: 79effc67-458f-4fa9-9b41-c36cedd117ed
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.225071
lat: 33.8858618
eave_height_m: 3.9
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000895
sculpt: sculpt.py
anchor:
  lon: -89.225071
  lat: 33.8858618
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ba79ce5684e56c043d83a8265f1404030d406cc684e56c0b0c8af1f62f14040f5db323b664e56c0e6ad5f5562f14040664f5d54664e56c0e4fd13b765f140406ba79ce5684e56c043d83a8265f14040
  bbox:
  - -89.2251524
  - 33.885807
  - -89.2249897
  - 33.8859166
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000895 — New Liberty School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

One-story wood-frame vernacular school, wood lap siding, hipped asphalt-shingle roof, brick-pier foundation; east facade three bays with entrance flanked by two 4/4 windows, north elevation two windows (four more closed), west two window openings, south shed-roof porch addition on 4x4 columns with metal roof and enclosed toilet portion at west end. Photos 1-5 exterior viewed.

## Match decision

Chosen GERS `79effc67-458f-4fa9-9b41-c36cedd117ed` v4, score 33.5, dist 6.5 m,
area 166.4 m², sources Microsoft ML Buildings. Nearest footprint 6.5m, score 33.5 (just below 34), no other candidate within 189m, at junction of Co. Rds 427/428: assumptive match flagged. 166.4m2 11.4x14.5m fits school+porch.
Anchor = footprint ring vertex-mean (-89.2250710, 33.8858618), never the NRHP point
(-89.22514295799994, 33.88574858100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.4×14.5 m frame (u at -90°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 3.9 m / total 6.1 m from nomination/photo
proportion. Held/identity flags: assumptive: score 33.5 below 34, nearest<=25m at road junction. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Angled recessed entrance modelled (angled cheeks, recess back wall, two classroom doors) flanked by the two 4/4 windows, front wall rebuilt with the recess opening; solid foundation band replaced by individual brick piers; south porch roof given light metal read. Regression/detail: window counts/rhythm and hip-roof/south-porch silhouette retained. Identity still assumptive (score 33.5, road-junction nearest footprint) - confirmation against photo orientation still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — New Liberty School (97000895)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 3.5
- Openings/bays: 3
- Features: 3
- Materials/colour: 3.5
- Footprint fit: 2.5

Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: The east entrance is a single door; Section 7 and Photo 1 give an angled, recessed entrance with two doors to the two original classrooms, flanked by two 4/4 windows.

## Evidence comparison

Section 7 and Photos 1-5: one-story wood-frame vernacular school, lap siding, hipped asphalt-shingle roof, brick-pier foundation, east three bays, north two windows (four closed), west two openings, south shed-roof porch addition on 4x4 columns with metal roof and enclosed toilet portion at the west end. Massing, hip roof, porch and toilet enclosure are present and window counts are right, but the foundation is a solid dark band rather than brick piers and the porch roof material does not read as metal. Match is assumptive (score 33.5, nearest footprint 6.5 m at the road junction, no other candidate within 189 m); geometry fits school+porch but identity is not independently confirmed.

## Specific fix instructions

1. Model the angled recessed double-door entrance and replace the solid foundation band with brick piers.
2. Confirm the assumptive footprint against the road-junction location/photo orientation before re-judge.

## Regression / detail pass

Window rhythm is regular and documented on all elevations; silhouette (hip roof, south porch) matches, entrance and foundation details aside.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Assumptive road-junction identity (score 33.5) remains unconfirmed against photo orientation, though the angled recessed two-door entrance, brick piers and metal south porch roof now match Section 7/photos.
footprintProblem: unsure-match

Regression/detail pass: Stage-5 vs stage-3: entrance/foundation/porch fixes evidenced, window counts and hip silhouette retained; no regression.
