---
nrhp_ref: '78001084'
name: Kettenbach, Henry C., House
state: idaho
county: nez-perce
city: Lewiston
address: 1026 9th Ave.
gers_id: c0026db5-fa95-40e5-9904-656816f3a087
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.017850525
lat: 46.411140225
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001084
sculpt: sculpt.py
anchor:
  lon: -117.017850525
  lat: 46.411140225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a6924b2d25415dc0338001ce9c344740eed4b72723415dc0338001ce9c344740eed4b72723415dc0a728f27fa234474088c4f30824415dc0a728f27fa234474088c4f30824415dc0b84b2c3aa33447404ceb257c25415dc0b84b2c3aa33447404ceb257c25415dc050ef98709e344740a6924b2d25415dc050ef98709e344740a6924b2d25415dc0338001ce9c344740
  bbox:
  - -117.0179129
  - 46.4110353
  - -117.0177707
  - 46.4112313
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001084 — Kettenbach, Henry C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: medium (size/form reassignment).

## Evidence (Section 7 read; Photos PDF viewed)

Two-and-a-half-story frame house, two abbreviated gables breaking front of truncated hipped roof, balustraded porch length of facade wrapping left side, Tuscan columns, porch roof two pediments corresponding to roof gables, beveled transoms. Photo front from northeast: wraparound porch, paired front windows, tall brick chimney left, dormer/gablets.

## Match decision

Rejected nearest f60227d7 (7.9x7.6 m) and 3b4c7f8f (8.2x6.3 m) as too small for a 2.5-story house (garage/neighbor scale); chosen c0026db5 (218 m2, 10.9x21.7 m L) by size/form convergence north of NRHP point, assumptive flagged. Front taken north per caption.
Anchor = footprint ring vertex-mean (-117.017850525, 46.411140225), never the NRHP point
(-117.01731866199998, 46.41105520000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.5x19.0 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.6 m / total 10.2 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.82, 0.78, 0.68, 1], roof [0.38, 0.34, 0.3, 1], accent [0.55, 0.42, 0.3, 1], texture wood.
Gaps: Porch wrap side (left in photo) modeled west; rear extent from footprint L only. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Unsure-match cap honest. Solid south porch block removed; house inset and wraparound porch rebuilt on north front + west side (deck, Tuscan columns, shed roofs, balustrade rails with entry gap, steps aligned to front door), porch pediments under seated front gablets, beveled transom panel, truncated hip cap, chimney seated. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 78001084

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Assumptive size/form reassignment to a 10.9x21.7m L footprint; model is an elongated 10.5x19m block with a solid porch block at the south end opposite the north front door/windows, so the wraparound porch does not connect to the facade.
footprintProblem: unsure-match

Truncated hip roof, two front dormer/gablets, paired front windows and tall chimney are present, but Tuscan wraparound porch, porch pediments and beveled transoms are missing.

## Final independent re-judge — stage-5

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-5.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus the
match record in README.md; regression-checked against the stage-3 scores
above. Painter ordering in the renderer clips some openings, so openings
were cross-checked against geometry calls and materials against sculpt.py
palette/material assignments. Pass bar: mean>=3.5, no category<3,
footprint>=3; merged/complex/unsure/identity footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Assumptive size/form reassignment to a 10.9x21.7m L footprint; house remains elongated against the compact 2.5-storey photo mass, so footprint fit is capped.
footprintProblem: unsure-match

Regression check vs stage-3 (2.40): improved, no regression. Wraparound porch now connects to the north front and west side with Tuscan columns, balustrade, pediments under the front gablets, beveled transom, truncated hip and tall chimney.
