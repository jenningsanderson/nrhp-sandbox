---
nrhp_ref: '86001579'
name: House at 170 Center
state: arizona
county: maricopa
city: Wickenburg
address: 170 Center
gers_id: 994eab75-1f86-493e-a9ba-b665895d1de5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.7320839875
lat: 33.96654793125
eave_height_m: 3.3
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001579.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001579.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001579
sculpt: sculpt.py
anchor:
  lon: -112.7320839875
  lat: 33.96654793125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005936ce01dd2e5cc03c0e2840b9fb4040b24d85d3dd2e5cc08408ddcab7fb4040311c19f5da2e5cc051bf0b5bb3fb40406041f56adb2e5cc0f8a75489b2fb40401f9dbaf2d92e5cc0110a0044b0fb4040981ea8aed72e5cc0c246a34cb4fb404019afd40eda2e5cc0e97129f8b7fb4040cc704dcbd92e5cc00d761e70b8fb404014820b68d82e5cc03e48aa4ab6fb40404b3fe1ecd62e5cc042b7f2edb8fb40409d96c4fed72e5cc0dca39295bafb4040a3c629dfd82e5cc01e6b4606b9fb404037662321db2e5cc04c6da983bcfb4040bfa552a2db2e5cc0ff5fd09dbbfb4040125cf635dc2e5cc023eefb81bcfb40409baf928fdd2e5cc0fa60191bbafb40405936ce01dd2e5cc03c0e2840b9fb4040
  bbox:
  - -112.7322892
  - 33.9663167
  - -112.731868
  - 33.9666905
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001579 — House at 170 Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

c.1925 brick Bungalow 40x35ft, multiple gable wood shingles, exposed rafters, 1/1 wood double-hung, central solid entry, entry porch with square stylized posts, 2 compatible side wings; photo shows cross-gable front, porch and chimney.

## Match decision

Chosen GERS `994eab75-1f86-493e-a9ba-b665895d1de5` v2, score 31.0, dist 9.0 m,
area 804.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Score31.0 dist9.0m but 805m2 merged complex; documented 12.2x10.7m house+side wings modelled inside west portion toward NRHP point. identity_held.
Anchor = footprint ring vertex-mean (-112.7320839875, 33.96654793125), never the NRHP point [-112.73228224299999, 33.96672760400003].
Identity: identity_held merged complex segment.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at -42.8°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): brick wall colour/texture encoded (was pale beige); exposed rafter tails, square stylized porch posts, entry surround. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.55, 0.32, 0.25, 1] (brick), ROOF [0.38, 0.3, 0.24, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.3 m / total 5.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001579 House at 170 Center

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3/3/3/2/1.5 = 2.50
Verdict: HELD
Largest discrepancy: merged 805 m2 complex footprint vs documented 40x35 ft brick bungalow modelled in its west portion, identity_held; brick colour also lost
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: brick Bungalow, multiple gable wood shingles, exposed rafters, 1/1 double-hung, central entry, entry porch with square stylized posts, two side wings, chimney. Renders show cross-gable massing, porch to one side and chimney, but the porch/central-entry relationship is weak from both front and opposite views and exposed rafters are absent. Materials fail the brick reading: README WALL is brick red-brown yet glTF 'wall' has no baseColorFactor, so walls render pale beige, not brick.

## Regression / detail check
Window rhythm is regular with no overlapping complication; porch posts and chimney match the photo silhouette, no dormer, signage or finial invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3/3/3.5/3.5/1.5 = 2.90
Verdict: HELD
Largest discrepancy: merged 805 m2 complex footprint vs documented 40x35 ft brick bungalow in its west portion, identity_held unchanged
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Brick fix verified: wall [0.55,0.32,0.25] renders red-brown brick (stage-3 pale beige). Exposed rafter tails, square stylized porch posts and entry surround added; cross-gable massing/chimney retained, porch/central-entry relationship still weak in this view.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
