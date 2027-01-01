---
nrhp_ref: '82004160'
name: Nielson, N. S., House
state: utah
county: sanpete
city: Mt. Pleasant
address: 179 West Main St.
gers_id: 310b8aac-840e-4de3-bf01-1758ed520e54
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.4587425
lat: 39.54645025
eave_height_m: 6.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004160
anchor:
  lon: -111.4587425
  lat: 39.54645025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a8380ebc5add5bc0320395f1efc54340d8bcaab35add5bc03067b62bf4c54340dc2bf3565ddd5bc0d05e7d3cf4c54340ada7565f5ddd5bc0027ff8f9efc54340a8380ebc5add5bc0320395f1efc54340
  bbox:
  - -111.458824
  - 39.546385
  - -111.458661
  - 39.546516
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004160 — Nielson, N. S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Victorian eclectic T-plan: central 2-story square tower with bell-cast mansard/ogee roof + iron cresting projecting from north facade, tripartite tower window, pedimented classical portico with balcony + round-arch entrance on triple columns, facade porch ending NW in circular conical-roof porch, Tuscan columns, garland frieze, leaded windows under limestone segmental arches. Photo p.1 viewed.

## Match decision

Score 90 point-in 198 m2 margin 55.3; accepted (adjacent 194 m2 trace south rejected, point in chosen).
Anchor = footprint ring vertex-mean (-111.4587425, 39.54645025),
never the NRHP point [-111.45870587499996, 39.54640763700007]. Footprint 197.9 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.8 m, total 11.6 m scaled from Section 7/photos
vs footprint; Overture height 5.04845666885376 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Central square tower enlarged/projected full scale with two-tier bell-cast/ogee pyramid + cresting finials, tripartite tower window, pedimented portico with balcony rail and triple entrance columns, circular conical porch enlarged; planar segmental-arch openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 82004160 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Central square tower with bell-cast/ogee roof, tripartite window, pedimented portico+balcony and circular conical porch are undersized/absent
footprintProblem: none
Fix instructions: Enlarge projecting tower+cresting, round-arch entrance on triple columns, circular porch, segmental-arch leaded windows

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Central tower undersized, bell-cast/ogee profile simplified; white lattice trim on tower/portico is real geometry, not painter artifact
footprintProblem: none
Regression check: Tower/circular conical porch/portico added vs stage 3, but lattice trim is complexity without evidence (regression)
Justification: T-plan brick house with tower and circular porch now identifiable, detail execution holds it. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
