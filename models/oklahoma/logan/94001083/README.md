---
nrhp_ref: '94001083'
name: Guthrie Armory
state: oklahoma
county: logan
city: Guthrie
address: 720 E. Logan
gers_id: c0a25017-0a50-4e91-9247-a2d620cce7a8
overture_version: 4
status: finished
held_reason: null
lon: -97.416911
lat: 35.883741
eave_height_m: 6.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001083
sculpt: sculpt.py
anchor:
  lon: -97.416911
  lat: 35.883741
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e40dd539ab5a58c042d6ae6422f141401077f52ab25a58c01829ef3e22f141403adf991ab25a58c03a8ec4701af141400e767929ab5a58c0f8fa5a971af14140e40dd539ab5a58c042d6ae6422f14140
  bbox:
  - -97.417124
  - 35.883619
  - -97.416697
  - 35.883862
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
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

# 94001083 — Guthrie Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

PHOTO-ONLY (Text PDF not digitized): WPA-type native stone armory, long one-story front, central stepped portal block with arched entry and diamond medallion, flanking wings grouped steel windows, corner turret-like piers with small caps, flat/stepped parapet, stone rustication. North-view photo viewed; no Section 7 text available.

## Match decision

Chosen GERS `c0a25017-0a50-4e91-9247-a2d620cce7a8` v4, score 90.0, dist 0.0 m,
area 1006 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score 90 area 1006m2. Anchor = footprint ring vertex-mean (-97.416911, 35.883741), never the NRHP point
(-97.41688018799994, 35.88368612700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.2×26.3 m block at frame centre (-0.0, 0.0), u at 1°,
   front S, roof flat, eave 6.2 m / total 8.4 m.
2. Openings: 7 front bays, 4 side bays, floors [0], window (1.2, 2.0) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.58, 0.52, 0.44, 1] roof [0.45, 0.46, 0.48, 1] accent [0.82, 0.78, 0.68, 1],
   texture stone.

Gaps/inference: text not digitized; interior drill-hall roof form inferred flat; label photo-only. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 94001083 Guthrie Armory
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination text/photo-only evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/4/3/4 = 3.50
Verdict: PASS
Largest discrepancy: text not digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: PHOTO-ONLY (Text PDF not digitized): WPA-type native stone armory, long one-story front, central stepped portal block with arched entry and diamond medallion, flanking wings grouped steel windows, corner turret-like piers with small caps, flat/stepped parapet, stone rustication. North-view photo viewed; no Section 7 text available. Model: 1. Massing: footprint-rooted 38.2×26.3 m block at frame centre (-0.0, 0.0), u at 1°, front S, roof flat, eave 6.2 m / total 8.4 m. 2. Openings: 7 front bays, 4 side bays, floors [0], window (1.2, 2.0) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt Match: score 90.0, dist 0.0 m, area 1006 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint score 90 area 1006m2. Anchor = footprint ring vertex-mean (-97.416911, 35.883741), never the NRHP point (-97.41688018799994, 35.88368612700003). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 win calls, 12 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
