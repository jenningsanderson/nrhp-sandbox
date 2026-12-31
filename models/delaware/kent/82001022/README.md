---
nrhp_ref: '82001022'
name: Moore House
state: delaware
county: kent
city: Smyrna
address: 511 W. Mt. Vernon St.
gers_id: e39339da-3a27-4b85-b60a-d70ddc1516ca
overture_version: 2
status: held
lon: -75.6141616
lat: 39.29593206
eave_height_m: 6.3
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001022
anchor:
  lon: -75.6141616
  lat: 39.29593206
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dd59603450e752c02786e464e2a5434020cb27d04ce752c0c4002e6ddda54340c1525dc04be752c0e7a2c629dfa54340494101254fe752c04a287d21e4a54340dd59603450e752c02786e464e2a54340
  bbox:
  - -75.6142703
  - 39.2958199
  - -75.6139985
  - 39.2960245
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8cef21f3-8062-4999-8e89-2f3534248f0f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001022 — Moore House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Moore House (511 W. Mt. Vernon St., Smyrna). Evidence: NPS Text Sec.7+continuation + Photos 1-6 viewed (north oblique, west oblique with diamond windows; stable/privy NOT modelled). 1868-69 two-story frame clapboard, grey/white trim, off-set double-pile 'house-on-house': 3-bay single-pile front section, wider rear section extending extra bay east, running hip-roofed porch across facade and filling ell on turned posts, front side-facing gable + centred cross gable, rear gables east/north, two-story shed-roofed rear kitchen section, bracketed deep eaves, 2/2 sash, three diamond windows west, corbelled brick chimney rear ridge. MATCH top exact-name score 64.3 dist 0.7m area 199. Frame u SE along footprint long axis (depth, front NW end u=-9.81, rear u=14.72), v NE; width v -3.24..4.85. Footprint is a crude 24.5x8.1m rectangle, far deeper/narrower than photo proportions - stretched, flagged. Anchor unverified.

Identity confidence: confident name/point (exact 'Moore House', dist 0.7m) but footprint shape poor. Chosen GERS e39339da-3a27-4b85-b60a-d70ddc1516ca v2,
score 64.3, dist 0.7 m, area 199.0 m2,
Overture height 4.694607257843018, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Moore House',
evidence ['dist 0.7m', "name-sim 1.00 'Moore House'"]. NRHP point [-75.61415010999997, 39.29587530100008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.6141616, 39.29593206), unverified.
No Mapillary used; NPS photos sufficient. Cache: cache-K5 (Text/Photos PDFs, extracted text, photo sheets).

Form modelled: 2-story grey clapboard house-on-house, cross-gabled front, running porch, rear shed kitchen, diamond west windows.
Footprint problem: crude 24.5x8.1m rectangle/199m2, depth stretched vs photos; rear wider section/ell not in outline.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.3 m, total 8.8 m. Eave 6.3/ridge 8.8m from Photos 1-2 proportions (2-story + attic gables); Overture height 4.69m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

- crude 24.5x8.1m rectangle/199m2, depth stretched vs photos; rear wider section/ell not in outline.
- Anchor unverified; heights from photo proportions, not measured.
- Judge review pending (held).

5. Stage-5 fix (judge KJ8, 2.9 HELD, footprint too-big): re-proportioned off the crude 24.5x8.1m rectangle — depth compressed to ~16.2m overall (front u=-8.1..-3.0, rear u=-3.0..3.6, kitchen shed to u=6.4) and the offset house-on-house restored: front single-pile section narrower (v to 3.5), rear section wider extending the extra bay east (v to 4.85), running porch across the facade and filling the ell, second front door moved to the rear section's east front face into the ell porch. West diamond windows are now true diamond outlines (2 down, 1 up) with the attic pair; facade bays regular. Footprint/GERS unchanged and still flagged too-big — the model no longer fills the stretched rear of the rectangle. Renders checked (facade/east/west) against Photos 1-4; awaiting re-judge.

## Judge reviews

Final scores: 2.5/3.0/3.5/3.5/2.0 = 2.9
Verdict: HELD
Largest discrepancy: Crude 24.5x8.1m rectangle stretches depth and loses offset house-on-house/ell, compressing facade end-on vs north/west photos.
footprintProblem: too-big

Judge KJ8, separate critical judge, did not sculpt. Rendered candidate.gltf and compared with cache-K5 nomination text/photos (Photos 1-4 house; stable/privy excluded).
Identity: confident building (exact name Moore House, 0.7m, score 64.3) but footprint shape poor; rear wider section/ell not in outline.
Massing/roof 2.5: front/rear/shed volumes and cross-gable present, but stretched narrow plan contradicts photo proportions. Openings 3.0: 3-bay facade, sash and three diamond west windows attempted (disc approximation), spacing distorted by plan. Features 3.5: running hip porch, turned-post columns, bracketed cornice, cross gable, rear chimney. Materials 3.5: grey clapboard/white trim plausible. Footprint 2.0: rectangle too deep/narrow, ell/offset lost. Regularity ok; no regression evidence beyond plan distortion.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Crude 24.5x8.1 m GERS rectangle still extends ~8 m beyond the re-proportioned model, so footprint fit fails despite the corrected house-on-house plan.
footprintProblem: too-big
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 match); rendered and compared with cache-K5 Photos 1-4/text (stable/privy excluded). Stage-5 fix addressed the prior largest discrepancy in the model: depth compressed to ~16.2 m, offset restored (narrower 3-bay front section, wider rear section with extra east bay, running porch across facade and filling the ell, second front door into the ell porch), west diamond windows now true diamond outlines (2 down, 1 up) rather than discs. Massing/roof 3.5, openings/bays 3.5 (regular facade/side sash, diamonds correct, no regularity regression), features 3.5 (hip porch on columns, cross gable, bracketed cornice, rear chimney — chimney still wall-coloured, not brick), materials/color 3.5 (grey clapboard/white trim). Footprint fit 2.5 — model deliberately no longer fills the stretched rectangle; the outline remains too-big and loses the ell/offset. Identity: confident building (exact name Moore House, 0.7 m, score 64.3); only the footprint shape is poor. No unevidenced complexity added.
