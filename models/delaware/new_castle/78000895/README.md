---
nrhp_ref: '78000895'
name: Maples
state: delaware
county: new_castle
city: Middletown
address: W of Middletown on Bunker Hill Rd.
gers_id: dd661be5-8782-4ab1-85aa-3496e2dcd124
overture_version: 2
status: finished
lon: -75.73789582857144
lat: 39.45496225714286
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000895
anchor:
  lon: -75.73789582857144
  lat: 39.45496225714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000246d99c239ef52c0ed4d67823cba4340f44185d93aef52c0042ed9c23dba43402997c62f3cef52c0945055fc3aba4340956d968139ef52c013dacde737ba43409c64501237ef52c028942af63cba434060b994a938ef52c0922a40ca3eba4340246d99c239ef52c0ed4d67823cba4340
  bbox:
  - -75.7380485
  - 39.4548311
  - -75.7377363
  - 39.4550412
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000895 — Maples

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

Identity confidence: confident — exact name 'Maples', score 59.0, dist 6.0 m, area 306.5 m2. Chosen GERS dd661be5-8782-4ab1-85aa-3496e2dcd124 v2,
score 59.0, dist 6.0 m, area 306.5 m2,
Overture height 4.552988529205322, name 'Maples', evidence ['dist 6.0m', "name-sim 1.00 'Maples'"].
NRHP point [-75.73799598199997, 39.45482707100007] (never the anchor). Anchor = footprint ring
vertex-mean (-75.73789582857144, 39.45496225714286), unverified.

## Evidence

Text: "The Maples is laid out in an L-shape. The L-shaped pattern is repeated in the front porch which returns around the end of the house, meeting the wing"; "facade... pierced by five openings on each floor and surmounted by a gable roof with dormers"; centre cross-gable "double-pitched roofline reminiscent of a mansard roof, a pierced bargeboard, and a balcony set under the window"; bracketed box cornice, two interior end chimneys, north gable two small attic windows, south gable window beside chimney. Photos 1-3 viewed (1912 postcard, west facade screened porch, cross-gable detail).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, cornices, porches,
   chimneys/dormers as documented; lettering not modelled.

Form modelled: Main 2.5-story five-bay block gable NW/SE, centre Graham cross-gable with balcony, facade dormers, screened L porch returning around south end, NE dining/kitchen wing at south end, end chimneys.

Heights: eave 6.6 m, total 10.2 m (see sculpt.py
SPEC note for derivation).

## Uncertainties / footprint problems

Porch modelled shallow outside SW footprint edge (footprint may already include porch/screen). Cross-gable mansard curve simplified to pyramid cap. Wing roof/openings partly inferred. Overture height 4.55 m below eave, unused.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised (candidate re-copied to stage-3 where noted).

## Stage 5 fix (judge NJ12 HELD 2.5/3.5/3.5/3.5/2.5=3.10)
Largest discrepancy addressed: main block reduced from footprint-filling 17.5 m facade x 11.5 m deep to a single-pile 2.5-story block (14.0 m five-bay facade x 6.0 m deep, eave 6.2 m, ridge 8.7 m; was eave 6.6/ridge 10.2 m); wing likewise slimmed (10.1x6.0 m, eave 5.6/ridge 7.6 m) and the full-rectangle foundation slab replaced by L-shaped foundations, leaving footprint area the polygon absorbs (porch/extra) empty rather than built on. Related: L porch moved inside the footprint (front strip + south return to the wing) with open screen framing (rails/mullions/columns) instead of solid dark screen panels; Graham cross-gable given a concave double-pitched profile (steep lower hip tier + shallower upper tier, trim bargeboard band, balcony retained) instead of a pyramid cap; documented shutters added on the facade upper floor; rear windows added. Regression check: five-bay rhythm regular, dormers/chimneys/balcony retained, silhouette now slim house + wing + screened porch as in Photos 1-2. Rendered and viewed (incl. facade-side flip): screened porch inside footprint, cross-gable profile and balcony visible. rounds/stage-5.gltf = candidate.

## Judge reviews

# Judge — 78000895 Maples (NJ12, separate critical judge)

Final scores: 2.5/3.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Main block is oversized (17.5 m five-bay facade x 11.5 m deep) with a dominant steep roof, where the text describes a single-pile 2.5-story house.
footprintProblem: too-big

Identity confidence: confident — exact Overture name 'Maples', 6.0 m.
Justification: Massing/roof 2.5 — L plan with wing and returning porch is right in kind, but main-block proportions and roof volume are inflated against Photos 1–2. Openings/bays 3.5 — five openings per facade floor, north gable attic pair and south gable window beside the chimney follow the text; shutters absent. Features 3.5 — centre cross-gable with balcony, facade dormers, bracketed cornice, screened L porch and end chimneys are all present, though the Graham gable's concave mansard-like profile is simplified to a pyramid cap and porch screens read as solid dark panels. Materials/color 3.5 — pale clapboard/shingle palette and patterned-shingle roof tone are plausible. Footprint fit 2.5 — footprint appears to absorb porch/wing area, and the porch is then modelled again outside the footprint edge, compounding the size.

## Re-judge NR13 (separate judge, stage-5 candidate = rounds/stage-5.gltf)
Re-judge scores: 3.5/4.0/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Screened L porch now reads as open framing rather than the fairly solid screened volume in Photo 2, and the footprint still absorbs porch/extra area left empty.
footprintProblem: too-big

Identity confidence: confident — exact Overture name 'Maples', 6.0 m.
Justification: Massing/roof 3.5 — stage-5 main block slimmed to single-pile 14.0x6.0 m, eave 6.2/ridge 8.7 m, wing slimmed likewise; L plan with returning porch and lower wing now matches Photos 1-2 proportions instead of a footprint-filling block, though wing/roof planes remain bulky in isometric render. Openings/bays 4.0 — five openings per facade floor with centre door behind porch, upper-floor shutters added, north gable attic pair, south gable window beside chimney, rear/wing rhythms regular. Features 3.5 — Graham cross-gable now has concave double-pitched profile (steep lower + shallow upper tier) with trim bargeboard band and balcony, facade dormers, bracketed cornice, end chimneys, L porch inside footprint with screen rails/mullions/columns instead of solid panels; pierced bargeboard simplified to a band and screen is more open than photographed. Materials/color 3.5 — palette pale clapboard [0.78,0.74,0.66] with clapboard texture, brown-grey patterned-shingle roof tone [0.34,0.30,0.27], dark green accent shutters, plausible against text/photos. Footprint fit 3.5 — porch no longer modelled outside the footprint and absorbed area is left empty rather than built on; polygon itself remains oversized for the house. Regression check: five-bay rhythm, dormers, chimneys and balcony retained, no new unsupported features.
