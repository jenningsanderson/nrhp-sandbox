---
nrhp_ref: 1049173
name: Hobson--Hill House
state: utah
county: cache
city: Richmond
address: 108 South 100 West
gers_id: 715f4288-fed6-49eb-a799-1ecc3d3aedad
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.8120466125
lat: 41.9202562875
eave_height_m: 4.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001125
anchor:
  lon: -111.8120466125
  lat: 41.9202562875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007ce42032f6f35bc055c444decdf54440450a0a28f9f35bc02c4597dccdf544407baa9e27f9f35bc0981b672ecbf544401b5aaec8f9f35bc0035c902dcbf544401b5aaec8f9f35bc00a95c9bac9f54440b04a3327f9f35bc00a95c9bac9f54440b04a3327f9f35bc0466bfb0dc9f54440e7244a31f6f35bc06feaa80fc9f544407ce42032f6f35bc055c444decdf54440
  bbox:
  - -111.8121206
  - 41.9201982
  - -111.8119014
  - 41.9203451
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001125 — Hobson--Hill House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Brick cross-wing Victorian Eclectic 1883-1905, older 1.5-story red-brick single-cell south with lean-to, c.1905 yellow-brick addition north projecting east+north, open porches east+north, east porch hipped roof three Tuscan columns with enclosed balcony above open balustrade under round arch + simple gable, yellow quoins, corbelled hoods, frame ell west. Photos p.1 viewed (east facade, balcony left).

## Match decision

Score 38.7, dist 1.3 m, margin 18.7; accepted.
Anchor = footprint ring vertex-mean (-111.8120466125, 41.9202562875),
never the NRHP point [-111.81188942899996, 41.92030039200006]. Footprint 258.3 m2,
dist 1.3 m, score 38.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.9 m, total 8.6 m. 1.5-story crosswing; eave 4.9/ridge 8.6 from photo; Overture h 4.93.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

East porch rebuilt full-scale: three Tuscan columns with capitals, entablature, balcony balustrade and large round-arch balcony opening under gable; two-tone brick via red-brown roof-mat band over older south cell vs yellow wall north addition, yellow trim quoins, corbelled hood brackets.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [18.7, 8.6, 15.6] m, ymax 8.6 m,
1702 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 04001125 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (east facade) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: East porch enclosed balcony under round arch + gable not readable; older red-brick south cell and yellow-brick north addition collapsed to one yellow palette (4-material limit).
footprintProblem: none
Fix instructions: Build east porch with three Tuscan columns, balcony/balustrade under round arch; split red/yellow brick masses, yellow quoins and corbelled hoods.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 342 -> stage2 776 -> stage3 936 (monotonic detail add, no stage-4 geometry change by judge). Bbox [18.7, 8.6, 15.6] m (x/y/z), ymax 8.6 m. Palette wall/roof/trim/accent = [[0.72, 0.58, 0.38], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: East enclosed balcony/round arch reads at az90, but two-tone brick is faked with a brown-red roof over the older south cell, blurring older red versus younger yellow masses.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 936 -> stage5 1702; bbox [18.7, 8.6, 15.6] m (x/y/z), ymax 8.6 m; palette [[0.72, 0.58, 0.38], [0.45, 0.28, 0.22], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Cross-wing massing, Tuscan porch columns, quoins and hoods improved; material separation remains wrong.
