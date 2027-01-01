---
nrhp_ref: 85001139
name: Stewart-Hewlett Ranch Dairy Barn
state: utah
county: wasatch
city: Woodland
address: Off UT 35
gers_id: 38655e90-8e49-46ea-8d5d-509f083d2db6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.13632726666667
lat: 40.55630416666667
eave_height_m: 5.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001139
anchor:
  lon: -111.13632726666667
  lat: 40.55630416666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a8e15b58b7c85bc0e207420d3a474440fa8e2b3fbac85bc000636cd73a474440e8db82a5bac85bc08495af7037474440ee9ef29eb9c85bc019f9612937474440a02c21c4bac85bc0f513ce6e2d47444048bce1e3b8c85bc04255f1eb2c474440a8e15b58b7c85bc0e207420d3a474440
  bbox:
  - -111.1363993
  - 40.5560584
  - -111.1361905
  - 40.5564832
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001139 — Stewart-Hewlett Ranch Dairy Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1934-35 Stewart-Hewlett Ranch Dairy Barn: 2.5-story frame barn, gambrel roof (modelled as steep gable/hip approximation), concrete foundation, vertical board-and-batten siding, about 34x150 ft, sliding double doors at each end, evenly spaced small multi-pane first-story windows along sides, hayloft doorways at wider intervals on second story, metal roofing, shed-roof lean-to on west side. Photos p.1 viewed (northwest corner, long side with lean-to). Section 7 read.

## Match decision

Top candidate score 35.5, margin 5.4 over second long barn trace 8a90d900, 505 m2, 4.5 m, length 47 m vs 150 ft = 45.7 m convergence; identity held (close second long trace, width includes lean-to).
Anchor = footprint ring vertex-mean (-111.13632726666667, 40.55630416666667),
never the NRHP point [-111.13620186699995, 40.55623300800005]. Footprint 505.3 m2,
dist 4.5 m, score 35.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.6 m, total 9.6 m. Eave 5.6/ridge 9.6 m 2.5-story gambrel barn; Overture height 2.16 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Modelled true gambrel profile (steep lower slopes, upper gable, stepped gambrel end walls), moved west openings onto lean-to face, board-and-batten on both long sides. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85001139 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Long barn, end sliding/hayloft doors, side window rhythm and lean-to read, but gambrel roof is replaced by plain gable and west windows sit behind lean-to.
footprintProblem: unsure-match

Fix instructions: Model true gambrel profile, move west openings to lean-to face, board-and-batten on both long sides, confirm against second long trace.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: True gambrel profile, lean-to and end doors now read, but side windows are tiny/sparse vs evenly spaced multi-pane rhythm in photo.
footprintProblem: unsure-match
Regression check: Windows regular but undersized; gambrel end overlaps; no floating features; long silhouette correct.
Justification: Board-and-batten/metal roof palette plausible; close second barn trace identity unproven, footprint fit below bar.
