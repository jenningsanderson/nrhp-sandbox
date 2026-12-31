---
nrhp_ref: 92001691
name: Schneitter Hotel
state: utah
county: wasatch
city: Midway
address: 700 N. Homestead Dr.
gers_id: cc22e66d-f40f-4bd5-9bfd-587c6f7d219c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.484880625
lat: 40.52261275
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001691.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001691.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001691
anchor:
  lon: -111.484880625
  lat: 40.52261275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008bb6741607df5bc0fc8a355ce4424440f6f301dc07df5bc03755f7c8e6424440f504d37a09df5bc0eaebf99ae54244405527b1b508df5bc0dfa5d425e34244408bb6741607df5bc0fc8a355ce4424440
  bbox:
  - -111.4849536
  - 40.522557
  - -111.4848076
  - 40.522668
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001691 — Schneitter Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

c.1886 Schneitter Hotel: two-story central-passage Federal style, brick walls, stone foundation, low-pitched truncated hip roof capped with wooden widows walk, virtually square plan symmetrical on all elevations, north facade five bays with central doors both stories, classically inspired two-story porch with tapered square columns, full-width open main-floor extensions, gabled roof over second story, rectangular balusters, pot-rock foundation with sandstone water table, replacement chimneys at corners/rear, 1/1 windows with flat moulded lintels, 1,152 sq ft per floor. Photos pp.1-2 viewed (north front and rear sunroom). Section 7 read.

## Match decision

Point-in-footprint top candidate score 90.0, 85 m2 vs 1,152 sq ft/floor = 107 m2 (porch/sunroom excluded from trace), square-plan convergence; identity held (area shortfall).
Anchor = footprint ring vertex-mean (-111.484880625, 40.52261275),
never the NRHP point [-111.48487962899998, 40.52260095500003]. Footprint 85.0 m2,
dist 0.0 m, score 90.0, sources ['Esri Community Maps'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.0 m. Eave 6.6 m (9'8" + 10'3" ceilings), widows-walk total 9.0 m per Section 7 ceiling heights.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Opened solid-box porch: full-width two-storey porch with tapered columns, baluster rails both levels, upper deck and gable roof, doors unblocked. Main footprint unchanged (trace too small; porch extension carries documented area). FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 92001691 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Square five-bay mass and widow's walk read, but two-storey porch lower level is a solid box blocking doors, full-width extensions absent, trace 85 m2 vs 107 m2/floor.
footprintProblem: too-small

Fix instructions: Open porch with tapered columns/balusters both levels, add full-width extensions, enlarge footprint to documented floor area plus porch.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Square five-bay mass and widow's walk read, but two-storey porch/extensions are not visible in render and trace is 85 m2 vs 107 m2/floor.
footprintProblem: too-small
Regression check: Windows regular; no floating features; flat truncated hip silhouette acceptable but porch missing from view.
Justification: Brick palette correct; footprint too small/identity held, fit below bar.
