---
nrhp_ref: 87000701
name: Murdock, Joseph S., House
state: utah
county: wasatch
city: Heber City
address: 115 E. Three-hundred N
gers_id: b2453dcd-f1c2-4850-ba07-be21a91af615
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.41125937
lat: 40.51178911
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000701.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000701.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000701
anchor:
  lon: -111.41125937
  lat: 40.51178911
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d6c1662552da5bc0a563737a834144405f60562852da5bc027fad74d844144407052e28453da5bc02dffc64384414440d576137c53da5bc0c454449781414440ac59c23552da5bc0be4f55a1814144408ffbfb3152da5bc09560167f8041444065c405a051da5bc07d1e4883804144408322cca351da5bc0ff10d19e814144404e85d3dd50da5bc0114eb0a4814144402a221ee450da5bc00a9fad8383414440d6c1662552da5bc0a563737a83414440
  bbox:
  - -111.4113476
  - 40.5117339
  - -111.4111857
  - 40.5118501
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
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000701 — Murdock, Joseph S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

Joseph Stacy Murdock House: two-story double-cell vernacular, locally quarried red sandstone random rubble, bush-hammered red sandstone lintels with chiseled margins over 2/2 sash, lime mortar, two red-brick chimneys in backside of clipped jerkin-head gables, asphalt shingle roof, slight cornice with flat fascia, bungalow cornice returns with semi-circle motifs, four bays wide asymmetrical window-window-door-window, second-story windows above each lower opening, twelve-light front door, gable porch on plain wood columns, blank east elevation, offset west windows. Photos p.1 viewed (southeast corner). Section 7 read.

## Match decision

Top candidate score 37.8, margin 24.4, 116 m2, 2.2 m. Confident.
Anchor = footprint ring vertex-mean (-111.41125937, 40.51178911),
never the NRHP point [-111.41126083299997, 40.51171445800003]. Footprint 115.5 m2,
dist 2.2 m, score 37.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 8.6 m. Eave 6.2/ridge 8.6 m two-story stone house; Overture height 2.86 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Rebuilt roof as clipped jerkin-head gables (main gable with clipped end slopes, inset gable triangles), east elevation left blank, offset west windows retained, bush-hammered lintels, red rubble stone tone, semicircle cornice returns. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 87000701 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 2/3/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Hip roof replaces documented clipped jerkin-head gables, blank east elevation is given windows, and red sandstone/cornice returns read pale and generic.
footprintProblem: none

Fix instructions: Rebuild jerkin-head gable roof, blank east wall, offset west windows, bush-hammered lintels, red rubble stone and semicircle cornice returns.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Two-storey stone mass and blank east wall present, but clipped jerkin-head gables barely read and cornice returns/lintels are token vs photo.
footprintProblem: none
Regression check: Windows regular; roof clips overlap walls; no floating features; silhouette boxy.
Justification: Red stone palette in sculpt.py, footprint confident; massing detail below pass quality.
