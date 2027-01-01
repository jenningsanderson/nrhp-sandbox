---
nrhp_ref: '82004156'
name: Johnson-Nielson House
state: utah
county: sanpete
city: Ephraim
address: 351 N. Main St.
gers_id: 2570775e-8e57-47d0-bf00-b1e8b9fb7790
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.58746043
lat: 39.3663649
eave_height_m: 5.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004156
anchor:
  lon: -111.58746043
  lat: 39.3663649
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f2c7597d9ae55bc0e534fa87e3ae43400553286698e55bc0443d3377e3ae4340e8f4616298e55bc0b5f2dc8ce4ae434000c4020498e55bc0f6b3588ae4ae434065e833fb97e55bc04ef3e90ce7ae43403a8ec4709ae55bc0d7a8e221e7ae4340f2c7597d9ae55bc0e534fa87e3ae4340
  bbox:
  - -111.5875543
  - 39.3663167
  - -111.5874012
  - 39.3664286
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

# 82004156 — Johnson-Nielson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story Queen Anne brick, irregular massing/varied roof planes, Eastlake molding, front two porches flanking half-octagonal 2-story projecting bay, octagonal tower with bell-cast roof+finial above south porch entrance, hip roof over north porch with gable triangular window, scroll ornament. Photo p.1 viewed.

## Match decision

Nearest 9.5 m score 30.5 (<34) 150 m2, size/frontage convergence on Main St; assumptive, identity held.
Anchor = footprint ring vertex-mean (-111.58746043, 39.3663649),
never the NRHP point [-111.58754610199998, 39.36651418500003]. Footprint 149.8 m2,
dist 9.5 m, score 30.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 5.6 m, total 9.6 m scaled from Section 7/photos
vs footprint; Overture height 3.9482593536376953 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (cache does not prove identity; not fixable in sculpt). Octagonal tower raised full scale (wall to 8.0, bell-cast cone to 11.0, finial to 11.9), half-octagonal bay enlarged/raised, twin porches deepened and separated with spindle rails, Eastlake brackets retained; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 82004156 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Identity held (9.5m, score 30.5) and cache does not prove identity; octagonal bell-cast tower, half-octagonal bay and twin porches are barely readable under dominant hip
footprintProblem: unsure-match
Fix instructions: First prove identity/address convergence; then raise tower+finial, project bay, separate twin porches, Eastlake trim

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven (9.5m, score 30.5); octagonal bell-cast tower/half-octagonal bay/twin porches still small under dominant hip
footprintProblem: unsure-match
Regression check: Tower roof/finial added vs stage 3, openings regular; no regression
Justification: Queen Anne brick form improved in opposite azimuth, but cache does not prove identity, stays HELD. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
