---
nrhp_ref: 84002077
name: Burke, Charles H., House
state: nevada
county: washoe
city: Reno
address: 36 Steward St.
gers_id: a9207fdf-e5eb-4939-b60b-bf58a7c17b9f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.80952352777778
lat: 39.52097381666667
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002077
anchor:
  lon: -119.80952352777778
  lat: 39.52097381666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000004ecaee13d1f35dc094e81b87b0c243407edef9eacff35dc0611514ababc24340e305c71bcff35dc0c6da8420acc243409c114a04cff35dc0c04b5fbeabc243404f04711ecef35dc0720a3c41acc2434096f8ed35cef35dc0789961a3acc24340374f75c8cdf35dc07efa74e1acc24340d2b47a3dcef35dc09bc530ccaec243401a4dd30ccef35dc0ca77dfe7aec24340fc1c1f2dcef35dc08e739b70afc2434085173378cef35dc0ff5657aab0c2434007df45a9cef35dc0cfa4a88eb0c243405562e822cff35dc04ba6af8cb2c243401fa8aed7cff35dc05d595826b2c243406ccf2c09d0f35dc099e7d209b2c24340c5cfdac8d0f35dc0049ec59cb1c24340364305e2d0f35dc022e5828eb1c24340e91b87b0d0f35dc0880c50bfb0c243404ecaee13d1f35dc094e81b87b0c24340
  bbox:
  - -119.8096361
  - 39.5208639
  - -119.809435
  - 39.5210739
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002077 — Burke, Charles H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1908 one-and-half-story wood-frame narrow clapboard transitional Queen Anne/Colonial Revival, rectangular, fieldstone foundation/full basement main floor raised, north facade one-story porch under projecting pedimented gable, compass bay triple window, oval-light door, cross-gable wood-shake roof dentil cornice, Palladian gable windows (Section 7; photo looking southwest).

Cache: `cache-tranche2-5b/84002077-Text.pdf`, `84002077-Photos.pdf`, `84002077-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top by distance: 7.7 m, score 32.3, 252 m2. Anchor = footprint ring vertex-mean (-119.8095235, 39.5209738),
never the NRHP point. Footprint 252 m2, score 32.3, dist 7.7 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 3 front bays, 3 side/rear bays, 1 floor(s),
   rect openings, features ['porch', 'bay_front', 'chimney', 'steps'].
3. Materials/refinement: palette/texture (clapboard), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.8 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 7.835639476776123 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/2.5/2.5/3/3 = 2.80 HELD. Largest discrepancy: Shed porch not pedimented gable; square bay not compass; Palladian/raised basement absent; oversize block.
Fix: Raised fieldstone basement, pedimented porch gable, compass triple bay, Palladian gable window, cross-gable shake roof, dentil cornice.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
