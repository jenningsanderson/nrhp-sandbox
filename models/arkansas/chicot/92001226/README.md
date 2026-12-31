---
nrhp_ref: '92001226'
name: Epstein, Sam, House
state: arkansas
county: chicot
city: Lake Village
address: 488 Lake Shore Dr.
gers_id: 2178b0c6-df9d-4ea3-9258-b652b35f0c03
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.2830651
lat: 33.32623474
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001226
sculpt: sculpt.py
anchor:
  lon: -91.2830651
  lat: 33.32623474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000026b506a51ed256c0790db045c1a9404038f2e5aa1ed256c0bc3088febfa94040cde506431dd256c08679eaecbfa940401bc8693e1dd256c085bb69e9c0a940404b38995d1cd256c0f70082dec0a94040513d88531cd256c0725ead24c3a94040f1a77cbe1cd256c0efdbb529c3a94040eb8b84b61cd256c024bb2decc4a94040497144ad1fd256c04e68ed11c5a94040ea680bbe1fd256c05cc6f253c1a9404026b506a51ed256c0790db045c1a94040
  bbox:
  - -91.2831874
  - 33.3261696
  - -91.2829789
  - 33.3263266
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001226 — Epstein, Sam, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
Two-story wood-frame Colonial Revival with Craftsman additions, T-plan: gable-roof front section intersected at rear by gable ell, asphalt shingles, novelty siding, brick piers, single-story gable front porch (stuccoed piers, square posts, half-timber/stucco pediment, bracketed cornice), wall dormer with triple diamond-pane windows behind porch, hipped dormer with diamond casements to north, two small interior brick chimneys through front gable peak + exterior chimney on rear ell gable end, three-sided pedimented bay on north, diamond panes in front windows, servant's quarters + garage also in nomination (not modelled).

## Match decision

Chosen score 90.0 point-in-footprint, area 267.8m2, margin 62.5 over Carlton House footprint to south; distinct GERS from 91000692, no duplicate claim.
Chosen GERS `2178b0c6-df9d-4ea3-9258-b652b35f0c03` v4, candidate score 22.2,
dist 17.8 m from its source record point, area 267.8 m²,
sources Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.2830651, 33.32623474), never the NRHP point [-91.28306541999996, 33.326189303000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 15.0×15 m
   on footprint axes (u at -90°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 6.2 m / total 8.8 m from nomination form and
story count. Wall [0.83, 0.8, 0.72, 1], roof [0.34, 0.32, 0.3, 1], accent [0.42, 0.38, 0.32, 1],
texture clapboard. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 92001226 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/92001226-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: north three-sided pedimented bay is a blank prism while generic side windows float off the wall in the render, and diamond-pane dormer windows are absent
footprintProblem: none

## Critique

T-plan two-story massing with gable front section and rear ell, single-story gable porch on stuccoed piers/square posts, wall dormer plus second dormer, three brick chimneys and novelty-siding palette match the nomination in outline. However the hipped dormer is simplified to a gable dormer, triple diamond-pane groupings are not shown, front openings are sparse, and side elevations use a generic rhythm instead of the documented bay/ell fenestration.

## Regression / detail check

Window regularity: front rhythm sparse but regular; floating side windows are a defect. Silhouette: dormers/chimneys present in correct count, hipped-vs-gable dormer form wrong; no invented signage.
