---
nrhp_ref: 91001545
name: Union Block
state: utah
county: box_elder
city: Brigham City
address: 57 S. Main St.
gers_id: 15e545a6-f1c8-4ba3-9735-1d9efb2d3ace
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01547485
lat: 41.509131275
eave_height_m: 8.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001545
anchor:
  lon: -112.01547485
  lat: 41.509131275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002059654bfb005cc08c135fed28c144401421753bfb005cc0b95741672dc14440bff968ccff005cc0a74874852dc144402435a3d5ff005cc0eb49aa0029c144402059654bfb005cc08c135fed28c14440
  bbox:
  - -112.0156149
  - 41.5090615
  - -112.015334
  - 41.5092017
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

# 91001545 — Union Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1892 Union Block: two-story two-part commercial block east side Main St, west principal facade row of tall second-story sash windows with eight-pane transoms, sandstone lintels, stepped brickwork, shell motifs over two centre windows, original large tin cornice removed 1984 (narrow tin strip remains - modelled as cap, not restored cornice), ground storefronts, rear expansion. Historic photo p.1 viewed (NW corner).

## Match decision

Point-in-footprint, score 90, 352 m2, margin 55.9; accepted.
Anchor = footprint ring vertex-mean (-112.01547485, 41.509131275),
never the NRHP point [-112.01550811699997, 41.509116138000024]. Footprint 351.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.3 m. Parapet 8.6, tin cap 9.3 m from photo (two tall stories); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Regular tall second-story sash row with transom bands and sandstone lintels; shell motifs over centre pair enlarged; stepped-brickwork brackets; narrow tin cap only (cornice not restored); ground storefronts enlarged.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 91001545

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

Largest discrepancy: Two-story block reads, but row of tall second-story sash with eight-pane transoms, sandstone lintels, stepped brickwork and shell motifs are sparse/absent; ground storefronts unreadable.

Fixes (next round, stage 5+): Regular tall sash row with transoms/lintels; shell motifs over centre pair; stepped brickwork; storefronts; narrow tin cap only (not restored cornice).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: Tall sash/transom row and storefronts read (rot1/rot2) but shell motifs/stepped brickwork weak; hip slab vs flat parapet.
footprintProblem: none

Justification: Narrow tin cap correctly not restored cornice; no regression. Below bar.
