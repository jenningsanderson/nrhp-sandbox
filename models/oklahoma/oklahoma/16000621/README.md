---
nrhp_ref: '16000621'
name: Mutual Savings and Loan Association Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 601-605 NW. 23rd St.
gers_id: 5fe0831c-b443-42a4-8565-c4386e0341fb
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: point-in-footprint but footprint merged strip
  (3369m2, 98x38m); modelled 48x24m portion at NRHP point. Awaiting judge.'
lon: -97.52321661
lat: 35.4936227
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000621
sculpt: sculpt.py
anchor:
  lon: -97.52321661
  lat: 35.4936227
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000006a204c40826158c02849320631bf4140f8e868b0846158c0bd08090731bf4140ecc781b2846158c05dc30c8d27bf41400b9c6c03776158c02107808527bf41400b9c6c03776158c0fd16f8e527bf41409cf232d4726158c03fd873e327bf4140a7131ad2726158c0cee38b5132bf4140a5773b0c776158c08d22105432bf4140a5773b0c776158c0170c530031bf4140e9503c1d7e6158c06a0aae0331bf41401ff1d01c7e6158c07b9d79de32bf4140958e28a3806158c0105d50df32bf414065389ecf806158c057c7968a32bf4140a0c0e03f826158c0ec866d8b32bf41406a204c40826158c02849320631bf4140
  bbox:
  - -97.5237242
  - 35.4933936
  - -97.5226331
  - 35.49374
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: point-in-footprint but footprint merged
    strip (3369m2, 98x38m); modelled 48x24m portion at NRHP point. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000621 — Mutual Savings and Loan Association Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Mutual Savings & Loan: one/two-story blond brick Modern Movement, flat roof parapet, concrete belt course, red stacked-brick wainscot, banded plate glass front (south, NW 23rd), hopper/multi-light side windows, two-story middle bay with projecting window, metal post sign at roof, raised brick squares. Nomination photos in text.

Cache: `cache-ok7-5/16000621-Text.pdf` + `16000621-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 5fe0831c-b443-42a4-8565-c4386e0341fb v2, score 90.0, dist 0.0m, area 3369m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 77.0 over next candidate. identity_held: point-in-footprint but footprint merged strip (3369m2, 98x38m); modelled 48x24m portion at NRHP point. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.52321661, 35.49362270), never the NRHP point
(-97.52276799999999, 35.493498000000045). Model frame u at -0.1°, model 48.0×24.0 m
centred (40.7, -13.7) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 7.6 m / total 8.3 m from nomination
stories/dimensions and photo proportion. Wall [0.78, 0.68, 0.52, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.55, 0.3, 0.24, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: point-in-footprint but footprint merged strip (3369m2, 98x38m); modelled 48x24m portion at NRHP point.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000621 Mutual Savings and Loan Association Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in-footprint but footprint merged strip (3369m2, 98x38m); modelled 48x24m portion at NRHP point.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mutual Savings & Loan: one/two-story blond brick Modern Movement, flat roof parapet, concrete belt course, red stacked-brick wainscot, banded plate glass front (south, NW 23rd), hopper/multi-light side windows, two-story middle bay with projecting window, metal post sign at roof, raised brick squares. Nomination photos in text. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 5fe0831c-b443-42a4-8565-c4386e0341fb v2, score 90.0, dist 0.0m, area 3369m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 77.0 over next candidate. identity_held: point-in-footprint but footprint merged strip (3369m2, 98x38m);  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in-footprint but footprint merged strip (3369m2, 98x38m); modelled 48x24m portion at NRHP point.
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Mutual Savings & Loan: one/two-story blond brick Modern Movement, flat roof parapet, concrete belt course, red stacked-brick wainscot, banded plate glass front (south, NW 23rd), hopper/multi-light side windows, two-story middle bay with projecting window, metal post sign at roof, raised brick squares. Nomination Stage-5 fix components: parapet, sign, reveals (evidence-supported: parapet, sign, reveals; unsupported/generic: none); triangles 1166->1178, bbox [48.1, 9.6, 26.7]->[48.1, 9.6, 26.7] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
