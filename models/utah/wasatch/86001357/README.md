---
nrhp_ref: 86001357
name: Bonner, George, Jr., House
state: utah
county: wasatch
city: Midway
address: 90 E. Main
gers_id: 711bf84f-90ac-4877-9355-f86493a673dd
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.47042311999999
lat: 40.51188877
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001357
anchor:
  lon: -111.47042311999999
  lat: 40.51188877
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000daf51ca21bde5bc0e45afe8d874144406ee0698d1cde5bc0bbdb508c87414440e5417a8a1cde5bc05d9d0887834144409f39909a1bde5bc0871cb688834144406999fb9a1bde5bc075971f13844144405776c1e01ade5bc00a57f61384414440b79503e21ade5bc0ebdbee8a85414440161406651ade5bc0809bc58b85414440753348661ade5bc08bcd7d2887414440daf51ca21bde5bc0cd8ef92587414440daf51ca21bde5bc0e45afe8d87414440
  bbox:
  - -111.4704927
  - 40.5118264
  - -111.470361
  - 40.5119493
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

# 86001357 — Bonner, George, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1877 George Bonner Jr. House, John Watkins: 1.5-story brick cross-wing L-plan, forward projecting gable intersected by side wing, central hall, rear kitchen ell, scroll-cut bargeboards on gables and small dormer on north front of side wing, decorative bracketed bay windows on north and east gables, pedimented wooden heads, classical front porch (early 20th c. replacement), brick painted red, white cut-sandstone quoins. Photos p.1 viewed (northeast corner, bay window). Section 7 read. Front modelled south to Main St; facade orientation inference labelled.

## Match decision

Top candidate score 37.1, margin 10.3, 118 m2, 2.9 m. Confident.
Anchor = footprint ring vertex-mean (-111.47042311999999, 40.51188877),
never the NRHP point [-111.47051875099999, 40.51184952800003]. Footprint 118.2 m2,
dist 2.9 m, score 37.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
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

Removed bay box overlapping porch at front centre; bracketed bay moved into east gable face clear of porch, scroll bargeboard + finial/pendant on front gable, pedimented window heads. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 86001357 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Cross-wing L, quoins and porch read, but bay window is a box overlapping porch at front centre rather than in principal gable, and scroll bargeboards are absent.
footprintProblem: none

Fix instructions: Move bracketed bay into north/east gable faces clear of porch, scroll-cut bargeboards, pedimented heads, confirm south-front orientation.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Cross-wing, bay and porch read, but model sits on a large empty base slab and scroll bargeboard/quoins are weak vs photo.
footprintProblem: none
Regression check: Windows regular; no floating features; empty slab distorts silhouette/footprint read.
Justification: Brick/white trim palette correct and footprint confident, but slab and weak detail keep mean below bar.
