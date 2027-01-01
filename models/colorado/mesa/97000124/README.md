---
nrhp_ref: 97000124
name: Land's End Observatory
state: colorado
county: mesa
city: Whitewater
address: Land's End Rd., 10 mi. W of CO 65
gers_id: 07c52b29-df39-427a-adda-64c48382bcfb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.22424617499999
lat: 39.02522375
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000124
sculpt: sculpt.py
anchor:
  lon: -108.22424617499999
  lat: 39.02522375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007972F2C7590E5BC0C3CEB9803C8343404ED603415B0E5BC053EBFD463B83434007CE19515A0E5BC05A86938F38834340FCC973D8580E5BC0CB694FC9398343407972F2C7590E5BC0C3CEB9803C834340
  bbox:
  - -108.2243197
  - 39.0251636
  - -108.2241727
  - 39.0252839
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000124 — Land's End Observatory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Lands End Observatory one-story T 43x33ft rough basalt stone, log sills vertical/diagonal logs gables, cross gables log rafters/purlins pointed ends wood shingles, basalt chimney west ridge, picture/casement windows concrete sills wood lintels.

## Match decision

score84 dist5m name margin84; 92m2 vs T bounding 132m2 close.
Chosen GERS `07c52b29-df39-427a-adda-64c48382bcfb` v1, score 84.1, dist 5.3 m,
area 92 m², margin 84.1, sources OpenStreetMap, Overture height None, name 'Lands End Observatory', evidence ['dist 5.3m', "name-sim 0.98 'Lands End Observatory'", 'road-name in building name'].
Anchor = footprint ring vertex-mean (-108.22424617499999, 39.02522375), never the NRHP point [-108.22416661499994, 39.025149046000024].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.5×8.8 m block (u at -61.6°, front +v), gable_u roof, 1 story.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.6 m / total 6.6 m — one-story rustic form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 97000124 Land's End Observatory (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/4/3.5 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: T-plan cross gables with log rafter/purlin ends simplified to single gable; basalt chimney present, picture windows sparse
footprintProblem: none
