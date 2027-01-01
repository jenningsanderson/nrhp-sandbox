---
nrhp_ref: '83003187'
name: Hansen, Peter, House
state: utah
county: sanpete
city: Manti
address: 247 S. 200 East
gers_id: 6e67f1e9-3f4c-4810-9553-0c8de09d3830
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.63294498
lat: 39.26194822
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003187
anchor:
  lon: -111.63294498
  lat: 39.26194822
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ce273cb283e85bc00182dec089a143403a7f6ec383e85bc0ebaddc6685a14340be0dd6a480e85bc0fdbca94885a143401d160f9480e85bc0a85082a389a14340ce273cb283e85bc00182dec089a14340
  bbox:
  - -111.6330422
  - 39.26188
  - -111.6328478
  - 39.2620164
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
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

# 83003187 — Hansen, Peter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1-story yellow-brick Type II pair-house, 3 rooms wide, symmetrical 6-opening facade, limestone foundation, no decorative features, straightforward vernacular. Photo p.1 long 6-opening facade, low gable viewed.

## Match decision

Nearest 14.9 m score 25.1, 241 m2 trace larger than house (additions/merged); model house inset in trace, assumptive identity held.
Anchor = footprint ring vertex-mean (-111.63294498, 39.26194822),
never the NRHP point [-111.63303675999998, 39.26174893900003]. Footprint 241.1 m2,
dist 14.9 m, score 25.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.6 m scaled from Section 7/photos
vs footprint; Overture height 5.077311038970947 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (241 m2 trace vs pair-house; cache cannot prove identity). Model inset to documented 1-story extent, low symmetrical gable retained/clarified (ridge lowered), regular 6-opening facade (4 windows + paired doors), limestone foundation plinth only under house, no invented ornament; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 83003187 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Identity held; hip roof contradicts low symmetrical gable in photo and 241m2 trace is larger than 1-story pair-house
footprintProblem: too-big
Fix instructions: Prove identity/inset extent; replace hip with low gable, regular 6 openings, limestone foundation, no invented ornament

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven and 241m2 trace larger than 1-story pair-house
footprintProblem: too-big
Regression check: Low gable restored vs stage-3 hip, 6-opening facade regular; improvement, no regression
Justification: Yellow-brick Type II form now matches photo, but identity/footprint held. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
