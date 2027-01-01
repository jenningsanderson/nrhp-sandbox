---
nrhp_ref: 07000519
name: Lawton National Guard Armory
state: oklahoma
county: comanche
city: Lawton
address: 600 Northwest Cache Rd.
gers_id: 89d90fd8-0906-4ab9-8c9e-854e614086d5
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive size-convergence match; awaiting
  judge; dome centre approximated within merged circular+office footprint'
lon: -98.397146075
lat: 34.622564545
eave_height_m: 5.0
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000519
sculpt: sculpt.py
anchor:
  lon: -98.397146075
  lat: 34.622564545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000042fd78f9679958c0db807456b04f41405f419ab1689958c02fdbf3a1b04f41408933750d699958c0bc2d477eb34f4140d06971216a9958c03eec8502b64f41408786c5a86b9958c0ba354470b74f414027bd6f7c6d9958c055562eafb74f41400ee896676f9958c0732d5a80b64f41401a620674709958c0bb6fc67ab44f414002c177f6709958c0f9db9e20b14f41401a620674709958c0364877c6ad4f4140278925e56e9958c043160e29ab4f4140870d60db6c9958c0fc0d2439aa4f4140dbe3e02d6b9958c0f0bb8eddaa4f4140a67796c5699958c03606f8c9ac4f4140b2255069699958c0364877c6ad4f4140dc909092689958c0ddbaf660ad4f414065187783689958c0dd787764ac4f41407fdf1a33649958c0f0bb8eddaa4f4140e506e863639958c0775fdf98af4f41400c18c9c3679958c093fc885fb14f414042fd78f9679958c0db807456b04f4140
  bbox:
  - -98.3975197
  - 34.6223823
  - -98.3966913
  - 34.6227931
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive size-convergence match;
    awaiting judge; dome centre approximated within merged circular+office footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000519 — Lawton National Guard Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Modern armory: dominant circular drill hall 146 ft diameter with concrete domed roof, 16+8 domed skylights, central ventilator, aluminum panel walls, attached rectangular office via glass vestibule, brick end/perpendicular walls, flat office roof, ribbon windows, red signs. Section 7 read; Photos viewed.

## Match decision

REJECTED nearest 162m2 fragment (16.6m, too small for 146ft-diameter drill hall); chose 2061.9m2 candidate at 20.6m by size/form convergence, score 19.4. identity_held assumptive.
Chosen GERS `89d90fd8-0906-4ab9-8c9e-854e614086d5` v2, score 19.4, dist 20.6 m,
area 2061.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 20.6m'].
Anchor = footprint ring vertex-mean (-98.397146075, 34.622564545), never the NRHP point [-98.39774418199994, 34.622576630000026].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 74.94×44.89 m on footprint axes (u at 166.2°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): existing drill-hall dome raised into a cone volume with central ventilator, ring of domed skylights and office-link vestibule emphasis; ribbon/clerestory glazing band across front. Addresses judge's largest discrepancy ("circular domed drill hall rendered as flat discs; dome volume, skylights and office link weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 5.0 m / total 8.1 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 07000519 Lawton National Guard Armory
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: circular domed drill hall rendered as flat discs; dome volume, skylights and office link weak
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Modern armory: dominant circular drill hall 146 ft diameter with concrete domed roof, 16+8 domed skylights, central ventilator, aluminum panel walls, attached rectangular office via glass vestibule, brick end/perpendicular walls, flat office roof, ribbon windows, red signs. Section 7 read; Photos viewed. Model: 1. Massing: exact Overture footprint prism, 74.94×44.89 m on footprint axes (u at 166.2°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letterin Match: REJECTED nearest 162m2 fragment (16.6m, too small for 146ft-diameter drill hall); chose 2061.9m2 candidate at 20.6m by size/form convergence, score 19.4. identity_held assumptive. score 19.4, dist 20.6 m, area 2061.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 20.6m']. A Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: circular domed drill hall rendered as flat discs; dome volume, skylights and office link weak
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds existing drill-hall dome raised into a cone volume with central ventilator, ring of domed skylights and office-link vestibule emphasis; ribbon/clerestory glazing band across front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
