---
nrhp_ref: '03000734'
name: Alamogordo Woman's Club
state: new-mexico
county: otero
city: Alamogordo
address: SE corner of 12th St. and Indiana Ave.
gers_id: f94da225-2fd6-4353-8e2a-2da0e8f1a262
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.9567039
lat: 32.90350745
eave_height_m: 5.2
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000734.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000734.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000734
sculpt: sculpt.py
anchor:
  lon: -105.9567039
  lat: 32.90350745
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004dfd17633b7d5ac09263a18ca773404011418b5b3b7d5ac01d531caca4734040063de5e2397d5ac0ac0d04b7a473404042f971ea397d5ac0211e8997a77340404dfd17633b7d5ac09263a18ca7734040
  bbox:
  - -105.9567497
  - 32.9034629
  - -105.9566581
  - 32.903552
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000734 — Alamogordo Woman's Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1936 WPA one-story Pueblo Revival, adobe/stucco, rectangular 80x52ft incl. 10ft portal along north front on five round wood posts with corbels/vigas, flat asphalt roof stepped/mixtilinear parapet, tapered corner pilasters, canales, double 10-light doors, exterior chimney south wall. Photos 1-2 viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `f94da225-2fd6-4353-8e2a-2da0e8f1a262` v4, score 39.6, dist 0.4 m,
area 80.5 m², sources Microsoft ML Buildings, Overture name None.
score 39.6 nearest 0.4m, but footprint is an 80m2 fragment of the 80x52ft building; model at nomination dims centred on fragment anchor, flagged.
Anchor = footprint ring vertex-mean (-105.9567039, 32.90350745), never the NRHP point
(-105.95675218999997, 32.903465416000074).
Footprint problem: fragment footprint (80m2 vs ~386m2 building); anchor may be off-centre.

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.4×15.8 m main block on footprint axes
   (u at 0°, front at +v, centre offset 0,0), roof flat, plus documented wings/towers where present.
2. Openings/features: 5 front bays, 4 side bays, 1 floor(s), rect openings, door at t=0.35.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 5.2 m / total 6.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: arched arcade portal wall replacing posts/slab, stepped-mixtilinear parapet with corner piers, light gravel roof (dark band removed), tall french doors/windows behind portal, sparse sides/no rear row. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
french doors/windows moved to wall behind portal (were overlapping arcade arches on portal face), cream adobe stucco + light gravel roof via baseColorFactor+light texture; fragment footprint unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
