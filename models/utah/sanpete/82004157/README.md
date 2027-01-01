---
nrhp_ref: '82004157'
name: Cox-Shoemaker-Parry House
state: utah
county: sanpete
city: Manti
address: 50 N. 100 West
gers_id: 4e293a1e-ff24-4719-813e-2144eecc23c4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.6385638
lat: 39.2662116
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004157.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004157.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004157
anchor:
  lon: -111.6385638
  lat: 39.2662116
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000054a7a89fdce85bc0842458c114a24340b70485e6dfe85bc037fdd98f14a24340160dbed5dfe85bc056ac2bb011a24340b3afe18edce85bc0a4d3a9e111a2434054a7a89fdce85bc0842458c114a24340
  bbox:
  - -111.6386658
  - 39.2661648
  - -111.6384618
  - 39.2662584
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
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

# 82004157 — Cox-Shoemaker-Parry House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

2-story oolite limestone double-pen c.1858, two square front rooms, 1-story rear T, originally symmetrical 6-bay double-door west facade restructured c.1880 with central passage + classical front porch, massive cut-stone lintels/sills, pedimented returns west, cream coursed ashlar, tall gable-end chimneys. Photo p.1 rear/side viewed.

## Match decision

Top candidate 25 m2 shed rejected by size; reassigned to 167 m2 at 6.7 m score 33.3, footprint incl rear T/porch fits double-pen+T; assumptive, identity held.
Anchor = footprint ring vertex-mean (-111.6385638, 39.2662116),
never the NRHP point [-111.63864195599996, 39.26631394200007]. Footprint 167.3 m2,
dist 6.7 m, score 33.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.2 m scaled from Section 7/photos
vs footprint; Overture height 2.900167942047119 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (reassigned match; cache cannot prove it). Gable/double-pen massing retained and clarified (judge's hip reading was render sorting), classical front porch enlarged full width/depth with pediment roof and 6 columns, stone lintel band, taller/wider gable-end chimneys; planar 6-bay/central-door openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 82004157 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 2/2/2/4/2 = 2.40
Verdict: HELD
Largest discrepancy: Identity held (reassigned 6.7m, score 33.3); hip roof and small porch contradict 2-story double-pen gable form with classical front porch in Section 7
footprintProblem: unsure-match
Fix instructions: Prove identity; restore gable/double-pen massing, 6-bay/central-passage facade, full classical porch, tall gable chimneys

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity unproven (reassigned 6.7m, score 33.3); 6-bay central-passage west facade and full classical porch not readable
footprintProblem: unsure-match
Regression check: Gable double-pen massing restored vs stage-3 hip (improvement), openings regular; porch undersized
Justification: Limestone double-pen + rear T + tall chimneys closer to Section 7, identity held. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
