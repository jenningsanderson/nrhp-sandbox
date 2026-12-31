---
nrhp_ref: 85000797
name: Bear River High School Science Building
state: utah
county: box_elder
city: Garland
address: 1450 S. Main St.
gers_id: 08048452-a040-4189-855d-527c79d46327
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.16271485
lat: 41.7256671
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000797.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000797.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000797
anchor:
  lon: -112.16271485
  lat: 41.7256671
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cf66d5e76a0a5cc0ea190cbfe5dc444046b1dcd26a0a5cc0b1755f84dfdc44409b4242ef680a5cc0942ea292dfdc444024f83a04690a5cc0ccd24ecde5dc4440cf66d5e76a0a5cc0ea190cbfe5dc4440
  bbox:
  - -112.162775
  - 41.7255712
  - -112.1626547
  - 41.725763
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000797 — Bear River High School Science Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1935-36 Bear River High School Science Building: two-story PWA Moderne red-brick rectangular box, pronounced central bay on principal (east) facade, decorative belt courses above both window rows, low parapet with concrete cap broken by castellations, ogee arch over recessed entrance with plaque + geometric relief. Heating plant/additions not modelled. Photo p.1 viewed (SE corner).

## Match decision

Top candidate 4.2 m, score 35.8, 201 m2 10x21.2 m, margin 8.7; huge named high-school footprint (14,598 m2) and gym rejected as campus buildings, science-building-sized rectangle accepted.
Anchor = footprint ring vertex-mean (-112.16271485, 41.7256671),
never the NRHP point [-112.16267270799995, 41.72580060300004]. Footprint 201.4 m2,
dist 4.2 m, score 35.8, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 8.4 m. Parapet 7.6, total 8.4 m from photo (two stories); Overture height 3.19 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Projected central bay east; castellations enlarged/multiplied breaking the parapet cap plus central castellation block; strong belt courses above both window rows; ogee-arch recessed entrance with surround and enlarged plaque/relief panel.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 85000797

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 3.10)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Two-story Moderne box and window rows read, but pronounced central bay, castellated parapet, belt courses and ogee-arch recessed entrance/plaque are faint.

Fixes (next round, stage 5+): Project central bay; castellations breaking parapet cap; strong belt courses above both rows; ogee arch, recessed entrance, plaque/relief panel.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3.5/3.5/3/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Castellated parapet/belt courses/ogee entrance present but faint; roof reads as hip slab rather than flat parapet.
footprintProblem: none

Justification: Central east bay projected, window rows regular; no regression. Below bar.
