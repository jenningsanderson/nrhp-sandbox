---
nrhp_ref: 92000893
name: Knudson Brothers Building
state: utah
county: box_elder
city: Brigham City
address: 63 S. Main St.
gers_id: a090cdae-8677-410f-91ae-e4c0e5aa3874
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01542268888889
lat: 41.50900476666666
eave_height_m: 8.4
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000893.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000893.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000893
anchor:
  lon: -112.01542268888889
  lat: 41.50900476666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000061cf80700015cc00542fc0d24c144408970dddeff005cc07182250d24c14440c25664cff9005cc06b4f24f323c14440b01985c9f9005cc05101e61027c144405c1b2ac6f9005cc04af6bea728c1444092bbbec5f9005cc0e516a9e628c144402059654bfb005cc08c135fed28c144402435a3d5ff005cc0eb49aa0029c14440d68052feff005cc08009810129c14440061cf80700015cc00542fc0d24c14440
  bbox:
  - -112.0156269
  - 41.5089096
  - -112.0152449
  - 41.5090639
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000893 — Knudson Brothers Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1914 Knudson Brothers Building: two-story two-part commercial block, restrained Neo-Classical influence, west Main St facade two historic storefronts with display windows/bulkheads/recessed entries/continuous transom, second level seven evenly spaced medium double-hung sash with transoms, flat parapet. Photo p.1 viewed (W facade).

## Match decision

Point-in-footprint, score 90, 529 m2, margin 55.9; accepted (trace includes rear depth).
Anchor = footprint ring vertex-mean (-112.01542268888889, 41.50900476666666),
never the NRHP point [-112.01544759799998, 41.50896431600006]. Footprint 528.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.4 m, total 9.1 m. Parapet 8.4, total 9.1 m from photo (two stories); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Strict seven-bay upper sash rhythm with transoms; two historic storefronts with enlarged display windows, bulkheads, recessed entries and continuous transom band; flat parapet cap strengthened.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 92000893

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 4.0 (mean 2.90)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Two-story block reads, but seven evenly spaced second-level sash/transoms and two historic storefronts with bulkheads/recessed entries/continuous transom do not read on visible elevations.

Fixes (next round, stage 5+): Strict seven-bay upper rhythm; two storefronts with display windows, bulkheads, recessed entries, continuous transom; flat parapet cap.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: Seven-bay west rhythm/storefronts read (rot2) but bulkheads/recessed entries faint; hip slab vs flat parapet.
footprintProblem: none

Justification: Continuous transom and parapet cap strengthened; no regression. Below bar.
