---
nrhp_ref: '98000916'
name: Lake Village Post Office
state: arkansas
county: chicot
city: Lake Village
address: 206 S. Cokley St.
gers_id: 87a22cae-62bb-4976-a042-06904242f094
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity held: chosen by size/form convergence 21m'
lon: -91.28384013
lat: 33.3304621
eave_height_m: 4.9
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000916
sculpt: sculpt.py
anchor:
  lon: -91.28384013
  lat: 33.3304621
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005cba38e029d256c067d075864eaa404090204bd52cd256c00de198654faa404060f8d2252dd256c03e9fb7674caa40406cc031152cd256c06ec72f174caa4040b4e2c0502cd256c09361cbe149aa4040ea2c697b2ad256c03aa6385849aa40402cc0d2542ad256c08c7049c44aaa4040f8fd9b1727d256c0f26904d149aa40401088218326d256c0d729fb534faa40409731aab129d256c01e32e54350aa40405cba38e029d256c067d075864eaa4040
  bbox:
  - -91.2840056
  - 33.3303633
  - -91.2836006
  - 33.3305745
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity held: chosen by size/form convergence 21m'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000916 — Lake Village Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
One-story Colonial Revival brick post office with full basement, brick atop poured-concrete foundation, eastern portion hipped asphalt roof with central cupola (12-pane stationary windows all sides, bell-cast pyramid roof, weather vane), flat roof with low parapet behind hip, rear addition flat roof + loading dock with flat shed roof, east front central door flanked by wood half-columns and concrete stairs, twin 8/12 double-hung windows flanking, 'UNITED STATES POST OFFICE' in brick below cornice, recessed areas with twin 6/6 windows and metal railings, north facade 8/12 + 2/2 half windows + recess, west facade 2/2 half + two 8/12, south four 8/12 on original + twin 20-pane on addition.

## Match decision

Nearest candidate (67.1m2, 18.8m, score 21.2) explicitly rejected as a small shed; chosen 601.8m2 footprint at 21.0m (score 19.0) by size/form convergence for 1-story post office + addition/dock. identity_held: assumptive, no name/address evidence in candidate data.
Chosen GERS `87a22cae-62bb-4976-a042-06904242f094` v4, candidate score 19.0,
dist 21.0 m from its source record point, area 601.8 m²,
sources Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.28384013, 33.3304621), never the NRHP point [-91.28341368099996, 33.33034256700006].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 19.0×30 m
   on footprint axes (u at -90°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 4.9 m / total 6.0 m from nomination form and
story count. Wall [0.58, 0.36, 0.28, 1], roof [0.34, 0.32, 0.3, 1], accent [0.8, 0.76, 0.68, 1],
texture brick. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 98000916 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/98000916-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3/4/4/2 = 3.2
Verdict: HELD
Largest discrepancy: 19x30 m elongated massing contradicts the documented essentially square plan with southwest addition, on an assumptive footprint chosen by size alone
footprintProblem: too-big

## Critique

One-story brick Colonial Revival form with hipped eastern roof, central cupola with windows on all sides, pyramid roof and weather-vane post, flat rear roof, loading dock with shed roof, central east door with half-columns and stairs, twin flanking windows and cornice/lettering band are recognizable. Recessed twin 6/6 areas are reduced to single edge windows, side fenestration is generic, awning/lettering are absent, and cupola/vane rise well above the stated total height.

## Regression / detail check

Window regularity: front twin rhythm regular, sides generic. Silhouette: cupola/vane correct in kind, no chimney/dormer invented; signage band blank.
