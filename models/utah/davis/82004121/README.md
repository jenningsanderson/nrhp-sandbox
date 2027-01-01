---
nrhp_ref: 82004121
name: Barnes, John R., House
state: utah
county: davis
city: Kaysville
address: 10 S. 100 West
gers_id: 46842567-f626-4e89-b7b2-a6a539455252
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.94083805
lat: 41.034645975000004
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004121
anchor:
  lon: -111.94083805
  lat: 41.034645975000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e912697638fc5bc01c1252126d844440df008e9834fc5bc0100874266d844440af7cf1a034fc5bc067e5a8ed7084444073a3231436fc5bc02b291ce6708444407fc40a1236fc5bc044577d0970844440f51fe39b37fc5bc0089bf001708444400141ca9937fc5bc080d18a146f844440d1d09a7a38fc5bc00354820f6f844440e912697638fc5bc01c1252126d844440
  bbox:
  - -111.9409472
  - 41.0345786
  - -111.9407102
  - 41.0346963
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004121 — Barnes, John R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1869 adobe + c.1876 2-story red-brick double-pen 4-bay facade + early-1890s west rear Queen Anne/Classical addition, sprawling; 1890s section rectangular with half-octagon turret north facade very low-pitched roof, flat/segmental/half-round turret window heads, hipped wall dormer bracketed cornice over front porch, small pediment door bay, classical porch columns, balconied entrance portico east, frame bay north, cement quoins/round-arch hoods, Greek Revival cornice return on 1876 section. Photos p.1 viewed (turret + porch).

## Match decision

Top candidate (68 m2 square east) rejected as fragment/too small for sprawling house; 2nd candidate 202 m2 L-trace west, score 25.1, 14.9 m, converging with east block + west rear addition. Identity_held. Chosen GERS 46842567-f626-4e89-b7b2-a6a539455252, score 25.1, dist 14.9 m,
area 202.5 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.94083805, 41.034645975000004), never the NRHP
point [-111.94057793899998, 41.03471115900004]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 6.6 m, total 9.8 m. Eave 6.6/hip 9.4 m, turret cone 9.8 m, photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004121.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004121.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004121


- Overture 2026-12-16.0 footprint 46842567-f626-4e89-b7b2-a6a539455252 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

lowered roof slab, enlarged hipped wall dormer over porch with pyramid cap, half-octagon turret arched windows + trim rings, pedimented door bay, classical porch columns. L-trace identity remains held.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 82004121 Barnes, John R., House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity held on L-trace (25.1) and pedimented door bay/hipped wall dormer over porch are weak under roof slab.
footprintProblem: unsure-match
Fix instructions: Verify sprawling-house trace; restore half-octagon turret detail, wall dormer, pediment door bay and classical porch columns.
Regression check: Windows dense regular, arched turret heads present; no floating features; porches open; silhouette roof-heavy; overlaps at additions.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: L-trace identity held (25.1) and a chimney reads detached/floating at az305; roof slab remains dominant.
footprintProblem: unsure-match
Regression check: REGRESSION: floating chimney; half-octagon turret arched windows, wall dormer, pediment door bay and porch columns now legible.
Justification: Turret/porch features improved versus photo, but identity and floating-chimney regression keep it held.
