---
nrhp_ref: '88001565'
name: Auditorium and Recreation Building
state: new-mexico
county: otero
city: Alamogordo
address: 1900 N. White Sands Blvd., NMSVH
gers_id: 606287db-8bd1-4a5c-afce-5e569a1030ab
overture_version: 2
status: finished
held_reason: null
lon: -105.9590499
lat: 32.91371333
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001565
sculpt: sculpt.py
anchor:
  lon: -105.9590499
  lat: 32.91371333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009f35e444607d5ac03a7fc97cf674404043931f4c657d5ac07c40457af6744040aed3484b657d5ac06cfb6882f27440406479573d607d5ac02b3aed84f27440409919ec3c607d5ac079533651f074404059198d7c5e7d5ac00e130d52f074404082983a7e5e7d5ac09ec838ebf87440406a954f45607d5ac00a0962eaf87440409f35e444607d5ac03a7fc97cf6744040
  bbox:
  - -105.9593077
  - 32.9135839
  - -105.958892
  - 32.9138464
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001565 — Auditorium and Recreation Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1930 one-and-half-story Decorative Brick, hipped asphalt roof, soffitted overhang brackets, metal casements with fanlites, continuous concrete sill, west entry Doric wood columns, side entries bracketed French-tile hoods, raised entry stairs. Photo west facade viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `606287db-8bd1-4a5c-afce-5e569a1030ab` v2, score 106.4, dist 0.0 m,
area 669.2 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Ditzler Auditorium/Recreation Center'.
score 106.4 point-in-footprint + name 'Ditzler Auditorium/Recreation Center'; footprint 669m2 larger than 100x60ft nomination boundary, includes later extent.
Anchor = footprint ring vertex-mean (-105.9590499, 32.91371333), never the NRHP point
(-105.95899039599999, 32.913686099000074).
Footprint problem: footprint larger than nomination boundary.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26×34 m main block on footprint axes
   (u at 90°, front at +v, centre offset 0.5,-5.2), roof hip, plus documented wings/towers where present.
2. Openings/features: 6 front bays, 5 side bays, 2 floor(s), arch openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 6.2 m / total 9.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: T-plan traced (west stem+east crossbar, twin hips), grand raised Doric portico with pediment/stairs replacing thin posts/slab, dark tall casements single system, quoins, bracketed tile side hoods, invented chimney removed. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
side-entry hoods deepened/widened with valances and brackets (were token), red brick via baseColorFactor+brick texture, asphalt hip. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
