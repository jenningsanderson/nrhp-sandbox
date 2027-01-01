---
nrhp_ref: '82003715'
name: Way House
state: oklahoma
county: wagoner
city: Wagoner
address: 411 2nd St., NE
gers_id: 917fc8fa-a4b4-43f1-b5ca-7a3b3a965218
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held: identity_held: rejected 1444m2 merged nearest;
  chose 114m2 candidate dist28.8m height8.1m matching tall 45x30ft house; awaiting
  independent judge'
lon: -95.372459
lat: 35.962311
eave_height_m: 6.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003715.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003715.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003715
sculpt: sculpt.py
anchor:
  lon: -95.372459
  lat: 35.962311
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002db06c8bd7d757c0796eebb82bfb414099f96937d5d757c096b5a8aa2bfb4140bd5c1f31d5d757c071a5434c2efb414050132285d7d757c0535e865a2efb41402db06c8bd7d757c0796eebb82bfb4140
  bbox:
  - -95.372531
  - 35.96227
  - -95.372387
  - 35.962352
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; identity_held: identity_held: rejected 1444m2 merged
    nearest; chose 114m2 candidate dist28.8m height8.1m matching tall 45x30ft house;
    awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003715 — Way House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Territorial Homes text+photos: 2.5-story rectangular clapboard 45x30ft intersecting gambrel/gable roof seven gables (three front), diamond/fish-scale shingle gables and floor band, 30ft slant-roof front porch round posts balustrade decorative band, front bay with awnings, attic 2/2 window louvered sides, brick chimney astride gable, 1950s rear one-story addition. Photos viewed.

## Match decision

Chosen GERS `917fc8fa-a4b4-43f1-b5ca-7a3b3a965218` v4, score 11.2, dist 28.8 m,
area 114 m², sources Microsoft ML Buildings, evidence [].
identity_held: rejected 1444m2 merged nearest; chose 114m2 candidate dist28.8m height8.1m matching tall 45x30ft house. Anchor = footprint ring vertex-mean (-95.372459, 35.962311), never the NRHP point
(-95.37247042199994, 35.962010115000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.7×9.1 m block at frame centre (0.0, -0.0), u at 0°,
   front S, roof cross, eave 6.6 m / total 10.8 m.
2. Openings: 4 front bays, 3 side bays, floors [0, 3.3], window (0.95, 1.9) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.92, 0.9, 0.84, 1] roof [0.25, 0.24, 0.23, 1] accent [0.88, 0.82, 0.7, 1],
   texture clapboard.

Gaps/inference: identity confidence medium; gambrel approximated cross-gable+dormers. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; hayloft door in front gable and entry cover; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: 'identity_held: identity_held: rejected 1444m2 merged nearest; chose 114m2 candidate dist28.8m height8.1m matching tall 45x30ft house; awaiting independent") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003715 Way House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: rejected 1444m2 merged nearest; chose 114m2 candidate dist28.8m height8.1m matching tall 45x30ft house; awaiting independent judge'
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Territorial Homes text+photos: 2.5-story rectangular clapboard 45x30ft intersecting gambrel/gable roof seven gables (three front), diamond/fish-scale shingle gables and floor band, 30ft slant-roof front porch round posts balustrade decorative band, front bay with awnings, attic 2/2 window louvered sides, brick chimney astride gable, 1950s rear one-story addition. Photos viewed. Model: 1. Massing: footprint-rooted 13.7×9.1 m block at frame centre (0.0, -0.0), u at 0°, front S, roof cross, eave 6.6 m / total 10.8 m. 2. Openings: 4 front bays, 3 side bays, floors [0, 3.3], window (0.95, 1.9) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in Match: score 11.2, dist 28.8 m, area 114 m², sources Microsoft ML Buildings, evidence []. identity_held: rejected 1444m2 merged nearest; chose 114m2 candidate dist28.8m height8.1m matching tall 45x30ft house. Anchor = footprint ring vertex-mean (-95.372459, 35.962311), never the NRHP point (-95.37247042199 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: rejected 1444m2 merged nearest; chose 114m2 candidate dist28.8m height8.1m matching tall 45x30ft house; awaiting independent judge'
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; hayloft door in front gable and entry cover; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
