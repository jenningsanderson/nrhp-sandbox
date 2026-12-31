---
nrhp_ref: 83003182
name: Scorup, John Albert, House
state: utah
county: san_juan
city: Bluff
address: UT 47
gers_id: 81e94937-beb0-4b79-a3a4-532d10cb3d64
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.549951325
lat: 37.285935300000006
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003182
anchor:
  lon: -109.549951325
  lat: 37.285935300000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000270fb0fb33635bc065ba21d797a442401de32fd230635bc065ba21d797a44240e7429bd230635bc03a8b28379ba44240270fb0fb33635bc03a8b28379ba44240270fb0fb33635bc065ba21d797a44240
  bbox:
  - -109.5500478
  - 37.2858838
  - -109.5498548
  - 37.2859868
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003182 — Scorup, John Albert, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Scorup House (1903-04), Bluff: large rambling 1.5-story coursed ashlar sandstone, hip-roofed central core with pedimented gabled wings projecting pinwheel-fashion west/north/east, wood-shingle gable siding, eight window/door dormers, segmentally arched windows with keystones, round-arched principal bay, veranda/balcony removed (Section 7; Photos pp.1-4 viewed).

## Match decision

Point-in-footprint 81e94937 score 90, 195 m2, margin decisive. Anchor verified.
Anchor = footprint ring vertex-mean (-109.549951325, 37.285935300000006), never the NRHP
point [-109.54997083699999, 37.28593276200007]. Footprint 194.6 m2, dist 0.0 m,
score 90.0, sources ['Esri Community Maps'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 4.8 m, total 7.8 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

coursed ashlar texture + shingle gable siding on pinwheel wings; eight dormers (was three), regular segmental-arch/keystone windows, round-arched principal entry bay with conical cap.

## Judge reviews

# Judge — 83003182 (UT-7, san_juan)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4/2.5/3.5/2.5/4.5 = 3.40
Verdict: HELD
footprintProblem: none

Largest discrepancy: Pinwheel wings read, but only ~3 dormers vs eight documented and segmental-arch/keystone window rhythm is sparse; ashlar/shingle gables are stucco.

Fix instructions: Add remaining dormers, regular arched windows with keystones, round-arched principal bay, coursed ashlar walls and wood-shingle gable siding.

## Re-judge (stage 5)

Re-judge scores: 4/2.5/3.5/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: Several arched windows and entry steps appear detached/floating at slab corners/edges in render, and base slab extends well beyond walls.
footprintProblem: none
Regression check: Pinwheel wings/dormers regular in count, but floating corner windows/steps fail regression check; roofs gabled/hipped correctly; round bay silhouette reads.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Massing, eight dormers, round-arched bay and ashlar/shingle palette are strong and footprint verified, but openings regression (floating/detached) is <3, so HELD despite mean.
