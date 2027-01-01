---
nrhp_ref: '83002096'
name: Railroad Exchange Building
state: oklahoma
county: muskogee
city: Muskogee
address: 2nd and Court Sts.
gers_id: 03d97879-5412-4dae-a3e4-96090a5a74f7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.37003572
lat: 35.74998808
eave_height_m: 25
total_height_m: 26.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002096
sculpt: sculpt.py
anchor:
  lon: -95.37003572
  lat: 35.74998808
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d7fdbedaacd757c02b3aed84f2df4140c8ec2c7aa7d757c00363d8bc05e04140e391d332add757c0428875f409e04140a6cc727eafd757c00b60cac001e04140b84bd180b0d757c00541367f02e04140b71a2323b1d757c01ea3e13900e04140945ee51ab0d757c03c044477ffdf4140e065868db2d757c082a158b8f6df4140d7fdbedaacd757c02b3aed84f2df4140
  bbox:
  - -95.370273
  - 35.7495886
  - -95.369597
  - 35.7503038
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002096 — Railroad Exchange Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

Eight-story red brick/masonry Railway Exchange ~75x115ft flat roof, facade two 50ft wings floors3-8, two-story base white terra-cotta ornament+ornate cornice, paired transomed first windows, Chicago windows second, vertical banding above, recessed entries.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `03d97879-5412-4dae-a3e4-96090a5a74f7` v2, score 90.0, dist 0.0 m,
area 2514 m², name None, sources OpenStreetMap, Microsoft ML Buildings.
merged footprint 2514m2 point-in (whole block); modelled nomination size on anchor
Anchor = footprint ring vertex-mean (-95.37003572, 35.74998808), never the NRHP point
(-95.36980481999996, 35.74982861700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24×36 m block on footprint axes (u at 156.5°, front +v),
   flat roof, eave 25 m / total 26.5 m.
2. Openings/features: 6 front / 8 side bays over 8 floor band(s); band,canopy,steps.
3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.42, 0.4, 0.38, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint merged: merged footprint 2514m2 point-in (whole block)") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002096 Railroad Exchange Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: footprint merged: merged footprint 2514m2 point-in (whole block)
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Eight-story red brick/masonry Railway Exchange ~75x115ft flat roof, facade two 50ft wings floors3-8, two-story base white terra-cotta ornament+ornate cornice, paired transomed first windows, Chicago windows second, vertical banding above, recessed entries. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans Model: 1. Massing: footprint-rooted 24×36 m block on footprint axes (u at 156.5°, front +v), flat roof, eave 25 m / total 26.5 m. 2. Openings/features: 6 front / 8 side bays over 8 floor band(s); band,canopy,steps. 3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.42, 0.4, 0.38, 1], water table, bands; lettering Match: score 90.0, dist 0.0 m, area 2514 m², name None, sources OpenStreetMap, Microsoft ML Buildings. merged footprint 2514m2 point-in (whole block); modelled nomination size on anchor Anchor = footprint ring vertex-mean (-95.37003572, 35.74998808), never the NRHP point (-95.36980481999996, 35.74982861700 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint merged: merged footprint 2514m2 point-in (whole block)
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Eight-story red brick/masonry Railway Exchange ~75x115ft flat roof, facade two 50ft wings floors3-8, two-story base white terra-cotta ornament+ornate cornice, paired transomed first windows, Chicago windows second, vertical banding above, recessed entries. Evidence quality: nomination Text read for all; Photos PDF Stage-5 fix components: reveals (evidence-supported: reveals; unsupported/generic: none); triangles 3788->3794, bbox [36.7, 25.4, 42.9]->[36.7, 25.4, 42.9] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
