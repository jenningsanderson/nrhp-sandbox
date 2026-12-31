---
nrhp_ref: "87000793"
name: "Lihiwai (Boundary Increase)"
state: hawaii
county: Honolulu
city: Honolulu
address: "41C Kepola Pl."
gers_id: a8d5d75c-c2ba-4d8e-90d4-de5cb9a2ff65
status: held
held_reason: "ML footprint likely partial (colonnade/balcony/double-ell not in outline); overlapping roofs obscure plan"
footprint_problem: too-small
lon: -157.8310336
lat: 21.3421938
eave_height_m: 6.45
total_height_m: 9.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000793.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000793.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000793
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-small
  held_reason: "ML footprint likely partial (colonnade/balcony/double-ell not in outline); overlapping roofs obscure plan"
  review_status: "independent re-judge after stage-5 fix (rejudge-6.json); see JUDGE.md"
  evidence_label: "nomination Text Section 7 + Photos 1-2 (NPS cache) viewed vs fresh render; rebuild exit 0, candidate hash = rounds/stage-6.gltf"
sculpt: sculpt.py
anchor:
  lon: -157.8310336
  lat: 21.3421938
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 01030000000100000005000000713ac95697ba63c077f700dd97573540dcd6169e97ba63c0c64d0d349f57354082fe428f98ba63c0f148bc3c9d5735401762f54798ba63c0a1f2afe595573540713ac95697ba63c077f700dd97573540
  bbox:
  - -157.831123
  - 21.342131
  - -157.830974
  - 21.342273
publishable: false
---

# 87000793 - Lihiwai (Boundary Increase)

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 4, lon/lat
outline). Rounds stage-1/2/3 saved in rounds/, rendered render.png and
compared with photo evidence. No generic generator, no photo textures.
County index/README are the coordinator's; not touched. HELD (prior mean 2.80), re-judge pending.

## Evidence

Nomination text read (Section 7): boundary increase adds east (guest) wing of Lihiwai, 41-C Kepola Pl; double-ell, 10 rooms, 4,200 sq ft under roof, main floor + basement, bluestone/concrete walls 1ft8in, beige cement wash, double-pitched hipped roof (orig. Spanish tile, now aluminum tiles), wide covered colonnade along south side and part of east ending in half-hexagonal balcony, casement windows (8 single, 4 double), exterior bluestone staircase, ceilings 8.5ft main / 11ft basement. Photos 1-2 viewed: single-storey hip-roof wing, wide louver/casement bands, entry stair with solid rails, colonnade at left.

## Match

Score 39.7, nearest 0.3m, 159.6m2 ML footprint; area fits one level of 4,200sqft two-level wing (~181m2/level). Larger 87be769a (424.9m2, 30.4m) rejected as main-house-scale, not the east wing added by this boundary increase. ML outline likely omits colonnade/balcony, flagged. Candidate score 39.7, distance 0.3 m,
area 159.6 m2, sources Microsoft ML Buildings.

## Stages

1. Massing: footprint-rooted blocks and roof forms per photo/text (sculpt.py).
2. Openings/features: doors/windows/porch-colonnade/stairs as documented.
3. Materials/refinement: base/eave bands, joists, palette; candidate judged HELD (mean 2.80).
5. Fix round (judge HELD, mean 2.80; verdict stays HELD pending independent re-judge): rebuilt as a double-ell, two-level wing -- real 11 ft basement exposed on the east/stream and south-east sides (west grade terrace masks it street-side), main floor above, double-pitched hip roofs following the two ells; thin-column shed replaced by the walled colonnade (2 ft 3 in bluestone low wall, posts, covered roof) along the south and part of the east, ending in a half-hexagonal unroofed balcony; exterior stair to basement level with solid stepped side walls; louvered casement bands expressed unobscured, basement windows/vents added; roof warmed to Spanish terracotta, dark plinth removed. Eave 6.45 m, total 9.25 m over the two levels.
6. Fix round (continuing judge HELD mean 2.80; verdict stays HELD pending independent re-judge): west grade terrace shrunk to a narrow strip masking the basement street-side (was a full slab); colonnade shed roofs raised so the louvered casement bands read unobscured; balcony rebuilt as a true half-hexagonal (trapezoidal) unroofed balcony with bluestone low wall on its three outer edges; documented details added -- colonnade doors, basement east door, concrete lintels over south casements, copper drain boxes, statue niche. Regression/detail pass: window bands regular, no complexity without text evidence.

## Palette

Wall [0.94, 0.91, 0.84, 1] (beige cement wash, text), roof [0.62, 0.38, 0.26, 1]
(Spanish terracotta tile, now aluminium, text), accent [0.32, 0.34, 0.38, 1]
(bluestone). Eave 6.45 m, total 9.25 m over the two levels (11 ft basement +
8.5 ft main ceilings, text).

## Judge summary (prior, intact)

Independent judge, stage-3 candidate: mean 2.80, verdict HELD. Largest
discrepancy: double-ell two-level plan with walled colonnade and
half-hexagonal balcony modelled as a one-level rectangle. Full scores and
fix instructions in JUDGE.md. No final verdict/score for stage-5/6 fixes --
independent re-judge follows.

## Gaps

Footprint problem: ML footprint (160m2) likely partial: colonnade/balcony/double-ell not in outline; model fits within, ell inferred. Only the photographed elevation(s) are
evidence; rear/side openings are regularised inference. Interior, exact
roof covering and colours unverified. Held pending independent re-judge.
