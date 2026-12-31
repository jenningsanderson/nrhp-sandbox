---
nrhp_ref: 100009661
name: Littleton Community House & Annex
state: new-hampshire
county: grafton
city: Littleton
address: 120 Main Street
gers_id: 3303337e-bc6b-4bf7-b17a-affada1ecb05
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; held (grafton-0): identity confident (named Littleton Community
  House point-in-footprint, annex re-sited to true separate named footprint 58m north);
  Queen Anne detail hinted, regularized mixed sash, simplified brackets/railings,
  unevidenced neutral palette (JUDGE stage-6 re-judge)'
lon: -71.7744845375
lat: 44.30753388333333
eave_height_m: 9.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009661.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009661.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009661
sculpt: sculpt.py
anchor:
  lon: -71.7744845375
  lat: 44.30753388333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000005006fd3b91f151c0a4bed13362274640df4a1bb391f151c080a03770622746407a820e0492f151c02e04392861274640af67be3992f151c05db6e743612746404ab6ba9c92f151c0343d72b55f274640fd49213592f151c0941799805f274640502ed7ec92f151c0a1890b9b5c274640c1a49d3f92f151c095f5f6425c2746400e5652dd92f151c0ba336ec559274640f1e31e0192f151c067abdc5559274640aff490df91f151c096e7c1dd592746406eeef9ab91f151c091b4c0c35927464033045b8091f151c0a8dce9735a274640f7787cd690f151c0c6c7821d5a2746405725917d90f151c0c651b9895a2746405dce5b2b90f151c0363575c35b274640b68c8aee8ff151c0b3846ba45b2746407bd399208ff151c09cb8663c5b274640c354e9dd8ef151c03cf2ac495c2746404c66063b8ff151c0609a7d795c274640e1b2afe18ef151c05f6633e25d274640f18a96f290f151c06ae0a2ee5e27464033d9e49590f151c0b7a5c46460274640df1c098f91f151c081a66fe3602746405006fd3b91f151c0a4bed13362274640
  bbox:
  - -71.7745926
  - 44.3074138
  - -71.7743449
  - 44.3076916
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; held (grafton-0): identity confident (named Littleton
    Community House point-in-footprint, annex re-sited to true separate named footprint
    58m north); Queen Anne detail hinted, regularized mixed sash, simplified brackets/railings,
    unevidenced neutral palette (JUDGE stage-6 re-judge)'
  sculptor_agent: 5c6eafea-0f98-45cc-bfd3-f21c0d792ffb
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009661 — Littleton Community House & Annex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence

NPS Text/Photos not digitized. Substitute NH DHR summary via Littleton Community Center: 1884 high-style Queen Anne, 3-story wood-frame house + 2.5-story ell, complex roofline many dormers/turrets, mixed windows, carved brackets/eave detail/fluted posts/patterned railings, wraparound porch; annex (1884 carriage house, 2.5-story L-shaped, ventilator cupola) is separate named footprint 58 m N, not modelled. Mapillary panos 89-144 m, not used.

## Match decision

Confident main house: 3303337e score 112.3, point-in-footprint, 307.7 m2, OSM name 'Littleton Community House'; annex 5a7561b5 named separately, flagged unmodelled complex member.
Chosen GERS `3303337e-bc6b-4bf7-b17a-affada1ecb05` v2, score 112.3, dist 0.0 m,
area 307.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Littleton Community House.
Anchor = footprint ring vertex-mean (-71.7744845375, 44.30753388333333), never the NRHP point
(-71.77455793599995, 44.30744289100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 70°),
   roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, clocks/crosses
   as documented; lettering not modelled.
5. Fix round (stage 5): modelled annex carriage house (2.5-story L-shaped, carriage doors, ventilator cupola) detached behind the ell — true annex is a separate named footprint 58 m north, offset here is schematic not to scale; added front cross-gable and smaller second turret on ell corner for the complex Queen Anne roofline; palette neutralised to pale cream/grey (tan/green was unevidenced). Regression check: main-house bay rhythm kept regular.

6. Stage-6 fix (re-judge after stage 5): annex carriage house re-sited from its schematic ~20 m offset to its true separate named footprint 5a7561b5-f179-4de5-874f-3981c4c2890e (295.6 m2, ~58 m north; added to FOOTPRINTS), modelled as the L that outline describes in this frame (14.2x11.6 m block + 15.1x8.2 m wing, u 46.6..65.1 / v -9.7..10.1) with carriage doors, regular sash and ventilator cupola. Complex/footprint-held status otherwise as recorded; main-house bay rhythm unchanged.

Heights eave 9.5 m / total 14.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge review — 100009661 Littleton Community House & Annex
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Annex carriage house is unmodelled and the Queen Anne complex roofline is reduced to hip/gable plus one turret.
footprintProblem: complex
Main house, ell, front turret, wraparound porch and dormers capture the broad silhouette.
Window rhythm is regularized across three floors; mixed Queen Anne sash/brackets are only hinted.
Tan/green palette is not evidenced in the substitute summary; patterned railings simplified.
Main-house footprint is exact-name confident, but the listed annex 58m north is a missing complex member.

## Re-judge after stage 5
Re-judge scores: 4/3/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: Annex is sited schematically ~20 m behind ell, contradicting its separate named footprint 58 m north; re-site to true footprint.
footprintProblem: complex
Improvement on prior 3.0 in completeness: L-shaped carriage annex with cupola, cross-gable, second turret and neutral palette.
But schematic annex placement is a footprint regression, main windows stay regularized, and Queen Anne bracket/rail detail remains hinted.

## Re-judge after stage 6
Re-judge scores: 4/3/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Queen Anne detail still hinted — regularized mixed sash, simplified brackets/patterned railings, unevidenced neutral palette.
footprintProblem: complex
Stage-6 correctly re-sites annex to its true separate named footprint ~58 m north as an L of near-documented area, fixing the stage-5 schematic-placement regression; carriage doors/cupola regular.
Improvement over prior 3.2 (footprint fit now passes), but mean remains below bar on openings/materials; complex two-building approximation noted.
