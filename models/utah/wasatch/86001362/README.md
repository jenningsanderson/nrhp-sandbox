---
nrhp_ref: 86001362
name: Coleman, William, House
state: utah
county: wasatch
city: Midway
address: 180 N. Center
gers_id: d2b36d82-31f4-4856-a8c7-5f01e4f51b2e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4719093
lat: 40.5156975
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001362
anchor:
  lon: -111.4719093
  lat: 40.5156975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003980d99832de5bc0e2fac10a01424440e065868d32de5bc04672439d03424440989647ed34de5bc0222697b503424440f1b09af834de5bc0beae1523014244403980d99832de5bc0e2fac10a01424440
  bbox:
  - -111.4719831
  - 40.5156568
  - -111.4718355
  - 40.5157382
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001362 — Coleman, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

c.1879 William Coleman House, John Watkins: 1.5-story brick cross-wing L-plan, forward projecting gable intersected by side wing, central hall, rear kitchen ell, scroll-cut bargeboards and small dormer on north front of side wing, pedimented heads over all openings, brick painted dark red, cut sandstone quoins, 1920s brick bungalow front porch; pot-rock granary NOT modelled. Photos p.1 viewed (northwest corner). Section 7 read. Front modelled south; orientation inference labelled.

## Match decision

Point-in-footprint top candidate score 90.0, 106 m2, margin 60.8. Confident.
Anchor = footprint ring vertex-mean (-111.4719093, 40.5156975),
never the NRHP point [-111.47184446099999, 40.51571794400007]. Footprint 106.5 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.2 m. Eave 4.6/ridge 8.2 m 1.5-story cross-wing Gothic Revival photo proportion.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Opened solid-wall bungalow porch: side walls replaced by low piers, posts with capitals and rail; scroll bargeboard/finial, east side-wing dormer, pedimented heads on front openings. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 86001362 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Cross-wing L and quoins read, but 1920s bungalow porch is solid side walls under a shed canopy and scroll bargeboard/dormer/pedimented heads are weak.
footprintProblem: none

Fix instructions: Open bungalow porch with posts/piers, scroll bargeboards, side-wing dormer, pedimented heads on all openings.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Cross-wing and opened bungalow porch read, but large empty base slab, weak bargeboard/dormer/pedimented heads vs photo.
footprintProblem: none
Regression check: Windows regular; no floating features; empty slab distorts footprint read.
Justification: Brick palette correct, footprint confident; mean below bar.
