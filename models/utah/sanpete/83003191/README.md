---
nrhp_ref: '83003191'
name: Nielsen, Jens, House
state: utah
county: sanpete
city: Ephraim
address: 192 W. 200 South
gers_id: 3f9b46f8-c54b-4347-9106-c089f3fde4aa
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.5916045
lat: 39.3564545
eave_height_m: 3.7
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003191
anchor:
  lon: -111.5916045
  lat: 39.3564545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ca198a3bdee55bc0446ff1f09ead434084bbb376dbe55bc0446ff1f09ead434084bbb376dbe55bc0d19332a9a1ad4340ca198a3bdee55bc0d19332a9a1ad4340ca198a3bdee55bc0446ff1f09ead4340
  bbox:
  - -111.591689
  - 39.356413
  - -111.59152
  - 39.356496
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003191 — Nielsen, Jens, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1-story limestone Type IV pair-house, tripartite plan + indented center porch, outer rooms coursed ashlar raised joints, center adobe plastered/marked as stone, rear shed frame extension. Photo p.1 long stone facade, recessed porch right, gable end viewed.

## Match decision

Top 58 m2 trace rejected too small for tripartite house; reassigned 134 m2 at 11.2 m score 28.8, 14.5x9.2 m fits; assumptive identity held.
Anchor = footprint ring vertex-mean (-111.5916045, 39.3564545),
never the NRHP point [-111.59146740699998, 39.35658236000006]. Footprint 133.5 m2,
dist 11.2 m, score 28.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 3.7 m, total 6.0 m scaled from Section 7/photos
vs footprint; Overture height 3.846031665802002 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (reassigned; cache cannot prove it). Tripartite plan deepened: indented center porch recess 2.2->2.9 m between outer stone rooms, center adobe-as-stone section in pale trim palette, rear shed extension added, porch columns/arch band; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 83003191 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity held (reassigned 11.2m); tripartite plan with indented center porch not readable, openings bowtie
footprintProblem: unsure-match
Fix instructions: Prove identity; indent center porch between outer stone rooms, center adobe-as-stone palette, rear shed extension

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity unproven (reassigned 11.2m); front openings sparse/asymmetric vs photo, indented center porch shallow
footprintProblem: unsure-match
Regression check: Indented porch and rear shed readable vs stage 3; opening rhythm regressed in completeness
Justification: Limestone tripartite pair-house massing fits, identity and openings hold it. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
