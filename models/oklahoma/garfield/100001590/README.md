---
nrhp_ref: '100001590'
name: Briggs, Eugene S., Auditorium
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: b0cf9054-2363-437a-98fe-25cbd8beb601
overture_version: 2
status: finished
held_reason: null
lon: -97.84310925
lat: 36.39615081666667
eave_height_m: 11.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001590
sculpt: sculpt.py
anchor:
  lon: -97.84310925
  lat: 36.39615081666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000053ded8fdf47558c053646314ba3242409f550b91f87558c0e21e4b1fba3242405173a895f87558c07fdb1324b6324240e05ba2c4f87558c0149bea24b63242400adb4fc6f87558c062c8a0c9b4324240d50f45dcf77558c00fca45c6b432424057a945e9f77558c049490f43ab3242404c885eebf77558c0146a9780a93242409afdcbfff57558c06e6de179a9324240b9f13856f37558c00932a770a9324240843a9b44f37558c0c6cf903bb632424007ee409df27558c008910c39b63242408a703898f27558c09b2ace07ba324240eff08dd7f27558c030eaa408ba324240259122d7f27558c0dc476e4dba32424060330a93f37558c09b86f24fba3242407d772b4bf47558c059c57652ba32424047d7964bf47558c02ae5b512ba32424053ded8fdf47558c053646314ba324240
  bbox:
  - -97.843309
  - 36.3957959
  - -97.8429318
  - 36.3963111
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 100001590 — Briggs, Eugene S., Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1957-58 Modern Movement auditorium: lobby/auditorium/stage-house blocks, buff brick curtain walls in tactile patterns, zigzag side walls, red-brick lobby with zigzag folded canopy over glass entry, tall stage house. Photos viewed (south lobby, aerial).

## Match decision

Chosen GERS `b0cf9054-2363-437a-98fe-25cbd8beb601` v2, score 108.3, dist 0.0 m,
area 1534.8 m², sources OpenStreetMap, Microsoft ML Buildings. named Eugene S. Briggs Auditorium, score 108.3 point-in, 1535m2; identity confident.
Anchor = footprint ring vertex-mean (-97.84310925, 36.39615081666667), never the NRHP point [-97.84313999999995, 36.39603000000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 11.0 m / total 13.5 m from nomination form and photo
proportion. Wall [0.72, 0.58, 0.42, 1], roof [0.55, 0.52, 0.48, 1], accent [0.45, 0.24, 0.18, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 100001590 Briggs, Eugene S., Auditorium
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1957-58 Modern Movement auditorium: lobby/auditorium/stage-house blocks, buff brick curtain walls in tactile patterns, zigzag side walls, red-brick lobby with zigzag folded canopy over glass entry, tall stage house. Photos viewed (south lobby, aerial). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 108.3, dist 0.0 m, area 1534.8 m², sources OpenStreetMap, Microsoft ML Buildings. named Eugene S. Briggs Auditorium, score 108.3 point-in, 1535m2; identity confident. Anchor = footprint ring vertex-mean (-97.84310925, 36.39615081666667), never the NRHP point [-97.84313999999995, 36.39603000000 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
