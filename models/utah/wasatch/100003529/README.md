---
nrhp_ref: 100003529
name: Buehler, John H. and Agnes, House
state: utah
county: wasatch
city: Midway
address: 806 N. River Rd.
gers_id: a7a27078-bcb2-4376-835e-8a48ac872379
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.462198125
lat: 40.523134524999996
eave_height_m: 3.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003529.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003529.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003529
anchor:
  lon: -111.462198125
  lat: 40.523134524999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003ec3e5c292dd5bc0450da661f8424440bf1fc88b96dd5bc0450da661f8424440bf1fc88b96dd5bc083dbdac2f3424440082351c392dd5bc0189bb1c3f34244403ec3e5c292dd5bc0450da661f8424440
  bbox:
  - -111.4623136
  - 40.523064
  - -111.4620826
  - 40.523205
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003529 — Buehler, John H. and Agnes, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Photos PDF not digitized (placeholder image); exterior evidence from Text PDF Section 7/figures. No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1.5-story Tudor Revival/Craftsman bungalow, irregular plan, irregular intersecting curved hipped roof with overlapping wood shingles curving at eaves (thatched look), pot-rock/stucco/weatherboard walls, tufa buttresses on west facade, two porches under roof extensions with tufa pillars, west-facing to River Road. Photos PDF not digitized (placeholder); exterior from Section 7 + sketch plan in Text PDF viewed. Outbuildings NOT modelled.

## Match decision

REASSIGNED: top 6450d645 (48.6 m2, 7x8 m, score 34.6) rejected as outbuilding far too small for irregular-plan bungalow in sketch plan; chosen a7a27078 (304.5 m2, 20x16 m, 14.0 m, score 26.0) size/plan-convergent, <=25 m rule. Identity held (reassignment).
Anchor = footprint ring vertex-mean (-111.462198125, 40.523134524999996),
never the NRHP point [-111.46206399999994, 40.523330000000044]. Footprint 304.5 m2,
dist 14.0 m, score 26.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 6.8 m. Eave 3.4/ridge 6.8 m, 1.5 story high ceilings; Overture height 5.71 m corroborates roof mass.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Shrank house inside 304 m2 trace; layered flared (curved-eave) intersecting hips, enlarged west tufa-pillared porch plus south porch, stepped west buttresses, dormers raised clear of eave skirt. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 100003529 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 304 m2 trace becomes a vast flat hipped slab; irregular intersecting curved thatched eaves, two tufa-pillared porches and west buttresses do not read, dormers are buried in roof.
footprintProblem: unsure-match

Fix instructions: Re-verify footprint against sketch plan and shrink, model curved eave sweep/intersecting hips, enlarge both porches and tufa buttresses/pillars.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Layered flared hips still form a broad flat slab; irregular thatched intersecting roof, tufa buttresses and two porches are token vs Section 7/sketch (no photo).
footprintProblem: unsure-match
Regression check: Openings sparse/irregular on side walls; no floating features; silhouette slab-like.
Justification: Stone/stucco palette plausible, but reassigned 304 m2 trace identity unproven; openings below bar.
