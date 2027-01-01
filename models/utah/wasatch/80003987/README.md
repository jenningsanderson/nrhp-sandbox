---
nrhp_ref: 80003987
name: Wootton, Attewall, Jr., House
state: utah
county: wasatch
city: Midway
address: 270 E. Main St.
gers_id: 2223045e-5416-443e-bc41-237d021d8d10
overture_version: 2
status: finished
held_reason: null
lon: -111.46614844999999
lat: 40.512363
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003987.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003987.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003987
anchor:
  lon: -111.46614844999999
  lat: 40.512363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000a0ed4ced5dd5bc097ac8a70934144403a98a839d4dd5bc07332cc6493414440161eea2dd4dd5bc0187f36cd964144407bc6191ed6dd5bc08ff74fdc964144408c03f923d6dd5bc09cd9531795414440c23060c9d5dd5bc049dbf813954144400a0ed4ced5dd5bc097ac8a7093414440
  bbox:
  - -111.4661951
  - 40.5123106
  - -111.4660754
  - 40.5124164
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003987 — Wootton, Attewall, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

c.1888 Attewall Wootton Jr. House: 1.5-story T-shaped vernacular brick cottage, Eastlake wood trim, porch across full width of front facade matched by side porch, dentilled cornice with partial return on gable facades, segmental-arched openings with 6/6 sash. Photos p.1 viewed (looking northwest, house faced south on north side of Main). Section 7 read.

## Match decision

Point-in-footprint top candidate score 90.0, 105 m2, margin 81.8. Confident.
Anchor = footprint ring vertex-mean (-111.46614844999999, 40.512363),
never the NRHP point [-111.46615445699996, 40.51231759900003]. Footprint 105.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.4 m. Eave 4.4/ridge 7.4 m 1.5-story cottage; Overture height 4.73 m corroborates.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Added matched east side porch (open, columns/rail/deck), dentilled cornice with partial returns, segmental-arch trim headers, Eastlake spindle band and column capitals on front porch. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 80003987 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: T-plan cross gable and full-width porch read well; matched side porch, dentilled cornice return and Eastlake trim are weak.
footprintProblem: none

Fix instructions: Add side porch equal to front, dentilled cornice with partial returns, segmental-arch 6/6 sash trim.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: T-plan, full-width front and matched side porches, segmental openings and dentilled cornice read vs photo; Eastlake trim still simplified.
footprintProblem: none
Regression check: Windows regular; no floating features; porch roofs meet walls cleanly; silhouette correct.
Justification: Brick/white trim palette correct, footprint confident; passes bar.
