---
nrhp_ref: '85003079'
name: Newport Hotel and Restaurant
state: oklahoma
county: wagoner
city: Wagoner
address: 202 S. Main
gers_id: 22b4f619-83e3-4e60-8da5-a4888a99e573
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.377445
lat: 35.95869
eave_height_m: 8.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003079
sculpt: sculpt.py
anchor:
  lon: -95.377445
  lat: 35.95869
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c480801024d857c0665c829dacfa41403525598723d857c015d8adafbffa41405b5b785e2ad857c0cdc98b4cc0fa414079e750862ad857c041c52753bbfa41405143650d28d857c0b80f2f3ebbfa4140d982948e28d857c07c5e961bb1fa41406e9bf39d29d857c0f3a89d06b1fa4140a96e89b729d857c02ab4626eadfa4140c480801024d857c0665c829dacfa4140
  bbox:
  - -95.377595
  - 35.958393
  - -95.377168
  - 35.958993
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003079 — Newport Hotel and Restaurant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photo: two-story brick/sandstone Plains Commercial hotel 67ft6x77ft4, three retail spaces lower, eighteen rooms upper, three-bay-wide configuration, original double-hung wood sash on two exposed elevations, east front nine upper windows in photo, striped awnings over storefronts, corbelled brick cornice. Photo viewed.

## Match decision

Chosen GERS `22b4f619-83e3-4e60-8da5-a4888a99e573` v1, score 90.0, dist 0.0 m,
area 1880 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score90 but 1880m2 merged block; modelled documented 67x77ft hotel at point within merged footprint. Anchor = footprint ring vertex-mean (-95.377445, 35.958690), never the NRHP point
(-95.37735823399998, 35.95862331300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.6×20.6 m block at frame centre (7.79, -7.33), u at 0°,
   front E, roof flat, eave 8.4 m / total 9.2 m.
2. Openings: 9 front bays, 4 side bays, floors [0, 4.2], window (0.95, 2.0) m
   kind rect with storefronts, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.45, 0.26, 0.22, 1] roof [0.25, 0.24, 0.23, 1] accent [0.88, 0.82, 0.7, 1],
   texture brick.

Gaps/inference: footprint merged/too-big; awning simplified slab. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band and awning brackets; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint too-big: footprint merged/too-big") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 85003079 Newport Hotel and Restaurant
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big: footprint merged/too-big
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photo: two-story brick/sandstone Plains Commercial hotel 67ft6x77ft4, three retail spaces lower, eighteen rooms upper, three-bay-wide configuration, original double-hung wood sash on two exposed elevations, east front nine upper windows in photo, striped awnings over storefronts, corbelled brick cornice. Photo viewed. Model: 1. Massing: footprint-rooted 23.6×20.6 m block at frame centre (7.79, -7.33), u at 0°, front E, roof flat, eave 8.4 m / total 9.2 m. 2. Openings: 9 front bays, 4 side bays, floors [0, 4.2], window (0.95, 2.0) m kind rect with storefronts, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dor Match: score 90.0, dist 0.0 m, area 1880 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint score90 but 1880m2 merged block; modelled documented 67x77ft hotel at point within merged footprint. Anchor = footprint ring vertex-mean (-95.377445, 35.958690), never the NR Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big: footprint merged/too-big
footprintProblem: too-big
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band and awning brackets; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
