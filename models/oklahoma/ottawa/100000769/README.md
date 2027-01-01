---
nrhp_ref: '100000769'
name: Walker, Isaiah, House
state: oklahoma
county: ottawa
city: Wyandotte
address: 69491 E. 134th Rd.
gers_id: 1c54d251-eade-427d-8b18-381cf66ddf67
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.633765
lat: 36.820782
eave_height_m: 5.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000769.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000769.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000769
sculpt: sculpt.py
anchor:
  lon: -94.633765
  lat: 36.820782
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000080e959b590a857c07619fed30d6942402e22e5828ea857c064dc1ece0d694240db238a7f8ea857c0c80be9f0106942402debfeb190a857c0da48c8f61069424080e959b590a857c07619fed30d694240
  bbox:
  - -94.633832
  - 36.820734
  - -94.633697
  - 36.82083
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000769 — Walker, Isaiah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 read (Photos PDF not digitized; text-only): 1872 two-story Gothic Revival house faces west, board-and-batten wood siding, two-story facade porch on four turned posts/stone piers with turned railings (1978 replacement), cross gable with central second-floor door, 4/4 windows flanking doors both floors, north gable end 1+2 windows, south gable end 2+2 with exposed stone foundation and lean-to, east concealed by 2000 one-story gable addition. Bunkhouse/barn/outbuildings not modelled.

## Match decision

Chosen GERS `1c54d251-eade-427d-8b18-381cf66ddf67` v4, score 90.0, dist 0.0 m,
area 126 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
score 90.0 point-in-footprint, dist 0.0m, area 126.4m2, margin 89.7; footprint 12.0x10.6m house+porch/addition. Anchor = footprint ring vertex-mean (-94.633765, 36.820782), never the NRHP point
(-94.63379669199998, 36.82077026400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-6.0,6.0]
   v[-5.3,5.3], u at -0.4°,
   eave 5.8 m / total 8.2 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.62, 0.58, 0.5, 1] roof [0.34, 0.32, 0.3, 1] accent [0.88, 0.86, 0.8, 1],
   texture wood.

Gaps/inference: text-only evidence (photos not digitized); awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): entry steps at central door. Addresses judge's largest discrepancy ("text-only evidence (photos not digitized)") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100000769 Walker, Isaiah, House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: text-only evidence (photos not digitized)
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 read (Photos PDF not digitized; text-only): 1872 two-story Gothic Revival house faces west, board-and-batten wood siding, two-story facade porch on four turned posts/stone piers with turned railings (1978 replacement), cross gable with central second-floor door, 4/4 windows flanking doors both floors, north gable end 1+2 windows, south gable end 2+2 with exposed stone foundation and lean-to, east concealed Model: 1. Massing: footprint-rooted rect u[-6.0,6.0] v[-5.3,5.3], u at -0.4°, eave 5.8 m / total 8.2 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not mo Match: score 90.0, dist 0.0 m, area 126 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. score 90.0 point-in-footprint, dist 0.0m, area 126.4m2, margin 89.7; footprint 12.0x10.6m house+porch/addition. Anchor = footprint ring vertex-mean (-94.633765, 36.820782), never the NR Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: text-only evidence (photos not digitized)
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
