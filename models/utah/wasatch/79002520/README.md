---
nrhp_ref: 79002520
name: Austin-Wherritt House
state: utah
county: wasatch
city: Heber City
address: 315 E. Center
gers_id: d745a87d-2c56-4cab-aecc-889dfebb429e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.407919525
lat: 40.50791855
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002520.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002520.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002520
anchor:
  lon: -111.407919525
  lat: 40.50791855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003f8d7bf31bda5bc06022de3aff40444046e059cc19da5bc0f4e1b43bff4044401140c5cc19da5bc03fdde5c70441444010f571231bda5bc0aa1d0fc70441444010f571231bda5bc0921dc0c705414440fd8348861cda5bc0921dc0c705414440fd8348861cda5bc01073ee1b044144400aede6f31bda5bc01073ee1b044144403f8d7bf31bda5bc06022de3aff404440
  bbox:
  - -111.407991
  - 40.507789
  - -111.4078246
  - 40.5079889
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002520 — Austin-Wherritt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1903 Austin-Wherritt House: large 2.5-story brick Queen Anne/Classical/Stick, dominating roof planes, rectangular classical porch full width with pediment on double columns, large projecting two-story bay left, second-floor small porch under roof overhang with Eastlake spindle band, stickwork king-post/braces/pendant in front and side gables, small ridge gable with lunette, rough-cut stone lintels/sills, west tripartite stair window with brick corbelling. Photos p.1 viewed (south side facing north). Section 7 read.

## Match decision

Top candidate score 25.4 (<34), 239 m2, 14.6 m, margin 25.4 over next; <=25 m rule with large-house size convergence. Identity held (score below bar).
Anchor = footprint ring vertex-mean (-111.407919525, 40.50791855),
never the NRHP point [-111.40769548499998, 40.50776312900007]. Footprint 239.0 m2,
dist 14.6 m, score 25.4, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 10.2 m. Eave 6.6/ridge 10.2 m 2.5-story proportion; no Overture height on trace.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Reduced depth to house proper with narrower rear ell; two-storey bay with segmented bell roof (cone removed), upper porch over front porch, Eastlake spindle bands, stickwork king-post/braces in front gable. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 79002520 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Full-width porch, bay and lunette present, but footprint depth makes an over-deep house, bay gets a cone roof, and second-floor porch/spindle band and stickwork gables are absent.
footprintProblem: unsure-match

Fix instructions: Reduce depth to house proper, correct two-storey bay roof, add upper porch, Eastlake spindle band and stickwork king-posts/braces.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Tiered porches, bay and stickwork gable read, but house remains over-deep with rear ell dominating side view vs photo.
footprintProblem: unsure-match
Regression check: Windows regular; porch roofs overlap bay; no floating features; silhouette tall but deep.
Justification: Brick palette correct; score-below-bar trace identity unproven, footprint fit below bar.
