---
nrhp_ref: 88000381
name: Compton, Alma, House
state: utah
county: box_elder
city: Brigham City
address: 142 S. 100 East
gers_id: 41ebb9bb-d54b-4b74-bf96-eb9671681ebd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.014598025
lat: 41.5068013
eave_height_m: 5.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000381
anchor:
  lon: -112.014598025
  lat: 41.5068013
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c6a8c6a6f0005cc081053065e0c044403705e8adf0005cc01e047866ddc0444027028bb2ed005cc07d0cb155ddc04440ec45feaaed005cc0e10d6954e0c04440c6a8c6a6f0005cc081053065e0c04440
  bbox:
  - -112.0146899
  - 41.5067546
  - -112.0145061
  - 41.506848
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000381 — Compton, Alma, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1908 Alma Compton House: 1.5-story Victorian Cottage, brick walls, stone foundation, rectangular narrow end (west) to street, front porch inset right front corner, gable-roof bay projecting from each side, bowed facade bay rough-faced brick, stone lintels/sills/water table, wood-shingle gable ends, original double-hung windows, rear frame porch + second-story balcony. Photos p.1 viewed (SE corner).

## Match decision

Top candidate 6.1 m, score 33.9 (<34), 153 m2, margin 4.4 over similar house south; <=25 m rule, nearest converges; identity held (score/margin).
Anchor = footprint ring vertex-mean (-112.014598025, 41.5068013),
never the NRHP point [-112.01447920399994, 41.50689388400008]. Footprint 153.4 m2,
dist 6.1 m, score 33.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.0 m, total 8.2 m. Eave 5.0/ridge 8.2 m from photo proportion (steep cottage gable); Overture height 4.82 m near eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Bowed facade bay enlarged with stone lintel/sill and continuous stone water table; inset front porch (right front corner) given solid roof, enlarged columns and rail; shingle courses on west gable end; rear porch posts and balcony rail strengthened. Identity vs southern neighbour remains held (margin 4.4).
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 88000381

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.5 (mean 3.00)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: unsure-match

Largest discrepancy: Steep cottage gable, chimney and side bays read, but bowed rough-faced facade bay, inset front porch and rear balcony are weak; match margin only 4.4 over similar house south.

Fixes (next round, stage 5+): Bowed bay with stone lintels/sills/water table; inset porch right front corner; shingle gable ends; rear porch/balcony. Confirm identity vs southern neighbour.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Bowed facade bay/inset porch/rear balcony present but weak under dominant roof; match margin 4.4 over southern neighbour unproven.
footprintProblem: unsure-match

Justification: Stone water table/lintels and porch/balcony strengthened; no regression. Identity-held.
