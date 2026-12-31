---
nrhp_ref: '99001615'
name: Railroad Section Foreman's House
state: mississippi
county: issaquena
city: Valley Park
address: No. 3 Railroad Rd.
gers_id: f1914029-bc3f-4270-b6f0-b2c660750510
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.8650058
lat: 32.6360649
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001615.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001615.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001615
sculpt: sculpt.py
anchor:
  lon: -90.8650058
  lat: 32.6360649
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000602aec585bb756c0c89d2d7b6d5140409bc69ba15db756c00a4b3ca06c514040ad79443b5db756c0410e4a9869514040128a085a5cb756c065e42cec695140406c5f402f5cb756c0d086b2a668514040ccb2ccc75ab756c06b03c12d69514040602aec585bb756c0c89d2d7b6d514040
  bbox:
  - -90.8650898
  - 32.6360062
  - -90.8649158
  - 32.6361536
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001615 — Railroad Section Foreman's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

One-story wood-frame gable-roofed cottage raised 4-5ft on brick piers, hip-roofed addition at south end, shed-roofed screened front porch on east, gray horizontal siding retained in porch, central chimney between front rooms, mostly 6/6 sash, rear porch/cabinet rooms and later rear bay; garage is secondary contributing and excluded. Photos 1-3 exterior viewed.

## Match decision

Chosen GERS `f1914029-bc3f-4270-b6f0-b2c660750510` v4, score 17.1, dist 22.9 m,
area 177.1 m², sources Microsoft ML Buildings. Nearest footprint 22.9m south, score 17.1, on Railroad Rd east of tracks: assumptive nearest<=25m with matching road, flagged. 177.1m2 irregular footprint includes porch/south addition; next candidate 29.3m north is smaller/rectangular and rejected as less consistent with porch+addition plan.
Anchor = footprint ring vertex-mean (-90.8650058, 32.6360649), never the NRHP point
(-90.86511481499997, 32.636333024000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×12 m frame (u at -90°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.6 m / total 7.4 m from nomination/photo
proportion. Held/identity flags: assumptive identity: score 17.1, nearest 22.9m; garage excluded. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Repainted to documented two-tone scheme (golden-yellow WALL upper / dark reddish-brown ACCENT lower board-and-batten, gray siding retained inside porch as trim proxy); solid black skirt replaced by individual brick piers under a thin floor plate; porch screened with panels between posts plus side screens; oversized octagonal rear bay/cone replaced by modest rectangular bay with low hip. Regression/detail: openings unchanged and regular. Identity still assumptive (score 17.1, nearest 22.9 m) - footprint re-verification against rejected northern candidate still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Railroad Section Foreman's House (99001615)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 2.5
- Materials/colour: 2
- Footprint fit: 2

Final scores: 3/3/2.5/2/2 = 2.50
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: Materials contradict Section 7: the restored board-and-batten walls are bold golden-yellow above and dark reddish-brown below, but the model is uniform grey; the raised house also sits on a solid black slab instead of open brick piers/posts.

## Evidence comparison

Section 7 and Photos 1-3: one-story gable-roofed cottage raised 4-5 ft on brick piers, hip-roofed south addition, shed-roofed screened east porch (gray novelty siding retained inside it), central chimney, mostly 6/6 sash, rear porch/cabinet rooms and later rear bay; garage excluded. Massing elements are present but oversized (16x12 m frame, exaggerated octagonal rear bay with conical roof), the porch is open-railed rather than screened, and the foundation skirt hides the pier structure. Match is assumptive: score 17.1, nearest footprint 22.9 m away, 177.1 m2 including porch/addition.

## Specific fix instructions

1. Repaint as the documented two-tone scheme (golden-yellow upper / dark reddish-brown lower board-and-batten; gray only inside the screened porch) and replace the solid skirt with individual brick piers/posts.
2. Screen the front porch, shrink the rear bay to the modest later bay in Photo 3, and re-verify the assumptive footprint against the rejected northern candidate.

## Regression / detail pass

Openings are regular but generic; silhouette is hurt by the solid base slab and oversized rear bay/cone, neither of which is in the photos.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Assumptive footprint (score 17.1, nearest 22.9 m) is still unverified against the northern candidate; two-tone paint, piers, screened porch and modest rear bay now match Section 7/photos, but the roof mass remains oversize.
footprintProblem: unsure-match

Regression/detail pass: Stage-5 vs stage-3: solid skirt and octagonal bay/cone removed, documented colours applied; openings regular, no regression beyond roof scale.
