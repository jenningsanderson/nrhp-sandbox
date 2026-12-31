---
nrhp_ref: 79002519
name: Wasatch Wave Publishing Company Building
state: utah
county: wasatch
city: Heber City
address: 55 W. Center St.
gers_id: 2eaad00c-1cef-4aa7-b731-45bf451d3365
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.4130232
lat: 40.50713545
eave_height_m: 5.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002519
anchor:
  lon: -111.4130232
  lat: 40.50713545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000051af4ad86dda5bc0c33fb676ec404440f68b232070da5bc01c430070ec404440508f6d1970da5bc0a724462ae7404440aab294d16dda5bc04e21fc30e740444051af4ad86dda5bc0c33fb676ec404440
  bbox:
  - -111.4130936
  - 40.5070546
  - -111.4129528
  - 40.5072163
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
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

# 79002519 — Wasatch Wave Publishing Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1901 Wasatch Wave Publishing building: one-story frame commercial, tall symmetrical north facade, Victorian cast-iron influence in wood cornices/pilasters/large plate glass, four pilasters, projecting dentilled main cornice broken by four brackets, tongue-and-groove sign board, shop-front cornice, three sections with central recessed paired doors flanked by show windows, transom band, stone sill; east side abuts next store, west side shiplap with five large 2/2 windows, top slanting from tall front to one-story rear. Photos p.1 viewed (north facade). Section 7 read.

## Match decision

REASSIGNED: top 2c5b50d5 named 'NorthEast Utah Educational Services' (245.8 m2, 25x10 m, north side) rejected, width/depth and side of Center St wrong for north-facing Wave front; chosen 2eaad00c (209.6 m2, 12x18 m south of Center, 11.5 m, score 28.5) storefront width/depth + east-abutment convergence, <=25 m rule. Identity held (reassignment).
Anchor = footprint ring vertex-mean (-111.4130232, 40.50713545),
never the NRHP point [-111.41288612899996, 40.50729432600008]. Footprint 209.6 m2,
dist 11.5 m, score 28.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.6 m, total 6.4 m. False-front top 5.6 m, rear roof 6.4 m max in spec total; tall 1.5-story front over one-story rear per Section 7/photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Reduced modelled depth inside trace so false front/storefront dominates; deeper pilasters, dentil bracket row, larger sign board, transom band, cornice returns, regular five west windows, roof sloping front-to-rear. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 79002519 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Tall false front/storefront exists but shed-roofed deep block dominates; four pilasters, dentilled cornice/brackets, sign board and five west windows read weakly.
footprintProblem: unsure-match

Fix instructions: Verify south-of-Center trace, sharpen pilasters/cornices/transom and sign board, regularise five west 2/2 windows, slope roof front-to-rear.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: False front/storefront is relegated to rear edge while a near-flat shed-roof block dominates, opposite the tall symmetrical facade in photo.
footprintProblem: unsure-match
Regression check: Flat/near-flat roof regression; windows sparse; no floating features; silhouette wrong for storefront.
Justification: Clapboard palette plausible; reassigned trace identity unproven and footprint fit below bar.
