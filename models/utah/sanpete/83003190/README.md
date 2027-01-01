---
nrhp_ref: '83003190'
name: Larsen, Oluf, House
state: utah
county: sanpete
city: Ephraim
address: 75 S. 100 West
gers_id: 39d3f8cf-4b68-41a4-8ab8-b42a49a1ae0d
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.58920025
lat: 39.35850075
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003190
anchor:
  lon: -111.58920025
  lat: 39.35850075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c0b0fcf9b6e55bc05de15d2ee2ad4340df313cf6b3e55bc0ec6d3315e2ad4340f7730af2b3e55bc0f6b3588ae4ad4340f03499f1b6e55bc097ab1f9be4ad4340c0b0fcf9b6e55bc05de15d2ee2ad4340
  bbox:
  - -111.589293
  - 39.358462
  - -111.589108
  - 39.358539
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003190 — Larsen, Oluf, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Rare Type I pair-house, 1.5-story adobe plastered/stuccoed white, gable facing street (west), symmetrical 2-over-3 gable facade, pedimented window heads, each side door + 2 windows under gabled wall dormer, paired internal stove chimneys, side portico. Photo p.1 white gable front + side dormer viewed.

## Match decision

Point-in 663 m2 merged trace rejected; reassigned nearest 130 m2 at 14.2 m, 15.9x8.5 m fits gable-to-street house; assumptive identity held.
Anchor = footprint ring vertex-mean (-111.58920025, 39.35850075),
never the NRHP point [-111.58922153199995, 39.35866625800003]. Footprint 130.1 m2,
dist 14.2 m, score 25.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 7.8 m scaled from Section 7/photos
vs footprint; Overture height 3.626065731048584 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (reassigned after merged trace rejected; cache cannot prove it). West gable-to-street 2-over-3 facade clarified with pedimented-head band, side gabled wall dormers enlarged, side/front portico enlarged; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 83003190 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity held (reassigned 14.2m after merged trace rejected); gable-to-street 2-over-3 facade and side dormers/portico weak
footprintProblem: unsure-match
Fix instructions: Prove identity; emphasize west gable facade, side door+2 windows under gabled dormers, pedimented heads

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven (reassigned 14.2m after merged trace rejected); gable-to-street 2-over-3 facade weak
footprintProblem: unsure-match
Regression check: Side dormer/portico strengthened vs stage 3, openings regular; no regression
Justification: White adobe gable-front house plausible, cache does not prove identity. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
