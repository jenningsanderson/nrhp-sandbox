---
nrhp_ref: 85001134
name: Hewlett, Lester F. and Margaret Stewart, Ranch House
state: utah
county: wasatch
city: Woodland
address: Off UT 35
gers_id: e49f099c-cd90-4ac0-908f-c1176753eb59
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.1264757
lat: 40.579038525
eave_height_m: 3.1
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001134
anchor:
  lon: -111.1264757
  lat: 40.579038525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000052770a5e19c85bc055c3d9081f4a4440a602380719c85bc0e6e555421c4a44403c2707fd16c85bc0a4dc22d51c4a4440e89bd95317c85bc0a8797d9c1f4a444052770a5e19c85bc055c3d9081f4a4440
  bbox:
  - -111.1265483
  - 40.5789874
  - -111.1264031
  - 40.5790897
publishable: false
footprint_problem: unsure-match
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

# 85001134 — Hewlett, Lester F. and Margaret Stewart, Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1929-30 Lester F. and Margaret Stewart Hewlett Ranch House: one-story log cabin, pyramidal hip roof, concrete foundation, squared logs lap-notched without chinking, north doorway off-center flanked by single double-hung window and horizontal band of five windows wrapping corner to seven windows on west facade, L-shaped enclosed porch north/west, central cobblestone fireplace. Photos p.1 viewed (northwest corner). Section 7 read.

## Match decision

REASSIGNED: top 1c70c16c (480.3 m2 diagonal merged outline, score 22.2) rejected as merged ranch/tree trace far larger than one-story log cabin; chosen e49f099c (102.0 m2, 12x11 m, 41.0 m, score 0) cabin size/shape convergence. Identity held (distance/reassignment).
Anchor = footprint ring vertex-mean (-111.1264757, 40.579038525),
never the NRHP point [-111.12691492999994, 40.579126271000064]. Footprint 102.0 m2,
dist 41.0 m, score 0.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.1 m, total 5.6 m. Eave 3.1/pyramid top 5.6 m one-story log cabin; Overture height 5.62 m corroborates total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Added L-shaped enclosed porch wrapping north/west window bands (glazed upper, knee wall, gentler shed roofs, posts), squared-log banding with plain texture instead of clapboard, enlarged cobblestone chimney with bands. Trace identity remains held. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85001134 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Pyramidal roof and five/seven window bands read, but L-shaped enclosed north/west porch is missing and log walls are clapboard-textured; reassigned trace is 41 m from point.
footprintProblem: unsure-match

Fix instructions: Confirm cabin trace, add L porch wrapping window bands, squared-log lap-notch texture, central cobblestone chimney emphasis.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Pyramidal roof over an oversize near-square block; five/seven window bands and L-shaped enclosed porch are weak vs photo.
footprintProblem: unsure-match
Regression check: Near-flat pyramid silhouette; window bands irregular; no floating features.
Justification: Log-brown palette but stucco texture in sculpt.py; reassigned trace 41 m away identity unproven.
