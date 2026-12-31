---
nrhp_ref: 80001275
name: Guild, John, House
state: hawaii
county: Honolulu
city: Honolulu
address: 2001 Vancouver Dr.
gers_id: b0e1e2a4-b1a5-4790-aa3f-dc7ab6e7a028
status: held
held_reason: "independent re-judge HELD mean 3.00; assumptive reassignment unverified: chosen 265 m2 L/notch footprint overlaps rejected 86.2 m2 fragment"
footprint_problem: unsure-match
lon: -157.822270375
lat: 21.3022231375
eave_height_m: 9.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001275
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "independent re-judge HELD mean 3.00; assumptive reassignment unverified: chosen 265 m2 L/notch footprint overlaps rejected 86.2 m2 fragment"
  review_status: "independent re-judge after stage-5 fix (rejudge-4.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.822270375
  lat: 21.3022231375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000000474c9a50ba63c02861a6ed5f4d3540eb85a7fc50ba63c09643e6255a4d3540e61027e64fba63c0756506e0554d3540ab5736184fba63c05d120c8c614d35403cc159a54fba63c00393c08b634d3540ad6296e24fba63c0d5be6f32604d3540fb720b0250ba63c0468ebe93604d3540da4b643050ba63c0e2444f255e4d354000474c9a50ba63c02861a6ed5f4d3540
  bbox:
  - -157.8223861
  - 21.3020916
  - -157.8221551
  - 21.3023002
publishable: false
---

# 80001275 - Guild, John, House

Standalone `sculpt.py` (no arguments, writes `candidate.gltf`; FOOTPRINTS
literal GERS/version/outline, WKB verified). Rounds `rounds/stage-1/2/3.gltf`
(massing / openings-features / materials-refinement = candidate).
`render.png` compared with photos. JUDGE.md present (independent judge, stage 3).

## Evidence
Nomination Text Section 7 + Photos 1-4 viewed (front/west, rear, east; B/W):
3-story wood-frame gable-roofed, elaborate figure-four bracketing, outset
square corner projections with intersecting gabled roofs on concrete-capped
tapered lava-rock pillars (fernery/sun rooms/kitchen), white wide/narrow
shingle banding, grouped double-hung sash, front porte-cochere on lava
pillars + inset centred porch + bay + gabled dormer, east lava chimney with
arched bonnet, rear lava-pillared porch across 1st floor, west trellised
courtyard + bracketed 3rd-floor bay.

## Match
No candidate score >=34 (top 33.1). Nearest 81627a96 (86.2 m2 square,
6.9 m) rejected: far too small/fragment for this large 3-story house.
Chosen b0e1e2a4 (265.0 m2, 16.3 m, score 23.7, irregular L/notch outline
u -12..10.1 x v -8.4..7.4 in 62 deg frame, overlapping the fragment at its
NE corner): size/shape/frontage convergence, assumptive and flagged held.
Other candidates are regular neighbouring houses.

## Stages
1. Massing: main block in footprint, gable roof, four corner projections
   with gabled caps, porte-cochere and rear porch roofs.
2. Openings/features: grouped windows all elevations, front door, dormer,
   bay windows, lava pillars, steps, east lava chimney + bonnet.
3. Materials/refinement: shingle banding lines, bracket rhythm under
   eaves, corner cap lines, rear porch rail.

## Palette / heights
White shingle walls (text: brown shingles painted white), dark roof,
lava-rock accent. Eave 9.2 m / total 13.0 m estimated, 3 stories.

## Gaps
Match assumptive/unverified; corner projection exact plan, porte-cochere
orientation, dormer/bay positions approximate from B/W photos; figure-four
bracket shape simplified to blocks; trellised courtyard not modelled.

## Stage 5 fix round (2026-12-30, pending independent re-judge)

Prior independent judge (JUDGE.md, stage 3): mean 2.40, verdict
HELD. Steepened main roof and added intersecting front/rear cross-gables; enlarged corner projections (4.0 m square, gable caps to 8.5 m) on tapered stacked lava-rock pillars with concrete caps; grouped double-hung sash in triples/pairs with fine muntin bars; centred front bay, enlarged gabled dormer, bracketed 3rd-floor side bays; porte-cochere rebuilt as gabled roof on lava pillars at front centre only, rear porch shed roof on lava pillars across rear; east lava chimney with pyramidal bonnet; whiter shingle walls [0.95,0.93,0.88] with banding and bracket rhythm.

Regression/detail pass: windows regular with fine muntins (no X-muntin or
irregular complexity), silhouette details checked against nomination
Text Section 7 and Photos (cache) before editing. Build verified:
`uv run python sculpt.py` exit 0, writes candidate.gltf; rendered with
pipeline/render_gltf_png.py and viewed; saved as rounds/stage-5.gltf.
No final verdict/score set here — independent re-judge follows.
