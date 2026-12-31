---
nrhp_ref: '96000639'
name: First Methodist Church
state: arkansas
county: lafayette
city: Lewisville
address: Jct. of Chestnut and 4th Sts., NW corner
gers_id: c175ffb3-b045-4662-bd6d-e27d235fb071
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; complex/merged ML ring footprint, wing division inferred
lon: -93.57908057
lat: 33.35856342
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000639.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000639.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000639
sculpt: sculpt.py
anchor:
  lon: -93.57908057
  lat: 33.35856342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ce86a17a106557c04167d2a6eaad4040f06ab933136557c01d1b26bfeaad4040325a4755136557c0ab84dd66e0ad4040923aa693116557c09f4ced56e0ad4040c7c33181116557c0c0f68205e6ad4040c23a44920f6557c08a3fe5f3e5ad4040c2514da40f6557c004882760e0ad4040acd6d3580c6557c01697f441e0ad4040771f36470c6557c073a1f2afe5ad4040d0c3bfbe0c6557c05b5f24b4e5ad4040ac4901b30c6557c0b813364de9ad4040ece4677e106557c08fc29a6fe9ad4040ce86a17a106557c04167d2a6eaad4040
  bbox:
  - -93.579305
  - 33.3584063
  - -93.5788744
  - 33.3587264
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; complex/merged ML ring footprint, wing division inferred
  sculptor_agent: b46910bf-3c5a-4f68-97aa-69ed04917085
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000639 — First Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`stage-5.gltf` (= candidate).
Status held: judge HELD stage-3 (3/3/3/4/2, merged footprint); stage-5 fix
awaiting independent re-judge.

## Evidence

Section 7 read; exterior photos embedded in the Text PDF viewed (south,
east, southwest, west and north views, plus interiors). The separate Photos
PDF returned a 1,924-byte PNG placeholder (not digitized separately), so
evidence is Text PDF text+embedded photos; Mapillary not used.
1913 Classical Revival brick Akron-plan church: single-story section wraps
east/south of taller sanctuary, recessed SE corner entrance with three stone
arches on a curved corner, square-headed stained glass (5 south, 5 east in
photos), raised brick parapet, built-up tar flat roof, stone foundation,
two narrow brick flues at the north end of the original section, later
two-story north anteroom addition stepping down east-to-west, 6-bay north
facade with 2/2 windows, otherwise unornamented.

## Match decision

Chosen GERS `c175ffb3-b045-4662-bd6d-e27d235fb071` v4, score 90.0,
dist 0.0 m (point-in-footprint), area 1035.7 m², margin 83.6 over the next
candidate (48.8 m² shed, score 6.4). Identity confidence high for the church
complex at the NW corner, but the ML footprint is a complex/merged ring
(40.0×35.4 m bbox) around a central notch, so the division into SE
sanctuary+wrap / east connector / north anteroom / west wing is inferred
from the footprint shape plus photos and is flagged in held_reason.
Anchor = footprint ring vertex-mean, never the NRHP point.

## Model / stages / palette / heights

1. Massing: ring plan following the footprint — west wing, north two-story
   anteroom stepping up to the east, east connector, south+east low wrap
   with curved SE corner cylinder, taller sanctuary block; all flat tar
   roofs with raised brick parapets.
2. Openings: 5+5 stained windows on south/east wrap, three SE stone arches
   (corner entrance + flanking), sanctuary upper windows south/east,
   6+5 anteroom windows north, west-wing tall windows, east connector windows.
3. Materials/refinement: stone foundation/cornice bands, stepped sanctuary
   parapet, two narrow brick flues, corner steps, anteroom floor band.
   Palette red-brown brick, dark tar roof, teal stained-glass accent, brick
   texture.
5. Fix round (judge largest discrepancy): undocumented merged west wing
   lowered 4.7→3.1 m and east connector 4.6→3.3 m, both with minimal
   parapet and sparse small openings instead of invented tall-window
   rhythms, so they read as subordinate service masses beside the
   sanctuary/wrap/anteroom; sanctuary upper south/east large windows
   replaced by small openings near the parapet (3 south, 2 east; raised
   wall largely blank as in photos); SE corner arch widened; sign board
   removed and roof overhangs/north extents pulled in (model extent
   40.53×36.92 m → 40.28×35.92 m vs 40.0×35.4 m footprint bbox). Central
   notch remains open/unresolved and the merged-footprint identity flag
   stands — no complexity added without evidence.

Heights: sanctuary eave/parapet 7.6–8.4 m, low wrap 4.35 m, north anteroom
6.5–7.1 m, from Section 7 storeys + photo proportion. Overture height
4.88 m is a merged-ring average and was not used as total.
Gaps/inference: central notch left open as in the footprint (courtyard vs
missed sanctuary roof unverified); west/east wing form and sparse openings
are subordinate placeholders for undocumented merged-footprint masses, not
documented architecture; one south-wrap door inferred.

## Judge reviews

# Judge — 96000639 First Methodist Church, Lewisville

Independent judge (did not sculpt). Evidence: nomination Section 7 and
exterior photos embedded in the Text PDF in cache-ar1-2 (south, east,
west and north views; separate Photos PDF is a not-digitized placeholder),
candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py
for palette and match data. Scores are massing/roof, openings/bays,
features, materials/color, footprint fit.

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: The model literalises the merged ML ring footprint — a long blank west wing, east connector and open central notch that Section 7/photos do not document as part of the 1913 Akron-plan church — so the nominated sanctuary-plus-wrap-plus-north-anteroom reads as a sprawling flat-roofed complex rather than the compact brick church in the photos.
footprintProblem: merged

## Critique

- Massing/roof (3): Correct flat built-up tar roofs, raised parapets,
  low single-story south/east wrap (4.35 m) against the taller sanctuary
  block and the two-story north anteroom stepping down east-to-west.
  But the west wing (about 35 m long) and east connector are given equal
  architectural weight with no nomination evidence, and the open notch
  between west wing, anteroom and sanctuary is unverified — Section 7
  describes ancillary rooms wrapped around the sanctuary, not a courtyard
  ring. Model extent 40.5 x 36.9 m also slightly exceeds the 40.0 x 35.4 m
  footprint bbox.
- Openings/bays (3): The documented rhythm is there on the principal
  elevations — 5 square-headed stained windows south, 5 east, three SE
  arches, north anteroom 6 upper / 5 lower 2/2 windows matching the north
  photo. Against that, the five large sanctuary upper windows modelled on
  the south (and three east) contradict the photos, where the raised
  sanctuary wall above the wrap is largely blank with only small openings
  near the parapet; west-wing tall windows and east-connector windows are
  inferred fenestration on undocumented wings.
- Features (3): Curved SE corner entrance bay, stepped sanctuary parapet,
  stone cornice/foundation bands, two narrow brick flues at the north end
  of the original section and a sign board are all present and correctly
  placed in kind. The three stone arches read weakly at render scale and
  the recessed corner entrance is not clearly recessed.
- Materials/color (4): Red-brown brick palette with brick texture, dark
  tar roof, pale stone trim/foundation and teal stained-glass accent match
  Section 7 (brick walls, stone foundation, asphalt/tar roof). The flat
  render does not show the wall texture, so this is judged from the
  script palette.
- Footprint fit (2): Point-in-footprint, score 90.0, identity of the
  church complex at the NW corner of Chestnut and 4th is not in doubt,
  but the footprint itself is a complex/merged ring (1,035.7 m2) that
  evidently absorbs later/undocumented wings. Following it literally
  inflates the nominated building; the division into sanctuary/wrap/
  connector/anteroom/west wing is inferred and the notch is unresolved.

## Regression / detail check

Window regularity is good where documented (even 5-bay south/east wrap,
6-bay north anteroom) and no irregular overlapping openings were added;
the defect is regularity applied where evidence is absent (sanctuary
upper wall, west wing). Silhouette details check out in kind: stepped
parapet rather than a spire/finial, two thin flues rather than chimneys
with caps, no dormers or signage lettering invented (sign board only).
Fix round should shrink or clearly subordinate the west wing/east
connector and notch, and blank/reduce the sanctuary upper south/east
windows to the small openings seen in the photos.

## Final re-judge (stage 5, independent — did not sculpt)

Final scores: 3.5/3.5/3.5/4/2 = 3.3
Verdict: HELD
Largest discrepancy: Stage 5 subordinates but cannot remove the merged-ring plan — the lowered west wing, east connector and open central notch still make the compact 1913 Akron-plan sanctuary-plus-wrap-plus-north-anteroom read as a sprawling flat-roofed complex, and none of that ring geometry is documented in Section 7 or the photos.
footprintProblem: merged

Evidence re-checked: Section 7 and exterior photos embedded in the Text
PDF in cache-ar1-2 (south elevation with 5 square-headed stained windows,
largely blank raised sanctuary wall and SE stone arches; east/north
views), stage-5 candidate render (candidate.gltf = rounds/stage-5.gltf,
extent 40.28 x 35.92 m, height 9.0 m incl. flues), README/sculpt.py
palette and match data.

- Massing/roof (3.5, was 3): Flat tar roofs, raised parapets, low
  south/east wrap against the taller sanctuary and stepping two-story
  north anteroom are right, and lowering the west wing to 3.1 m and east
  connector to 3.3 m with minimal parapets correctly demotes them.
  They still occupy most of the 40 m plan, so the silhouette remains a
  ring complex rather than the photographed church.
- Openings/bays (3.5, was 3): The stage-3 error is fixed — sanctuary
  upper south/east walls are now largely blank with only small openings
  near the parapet (3 south, 2 east), matching the south photo; 5+5
  stained windows, three SE arches and the 6/5 north anteroom rhythm
  stand. Sparse west/east-wing openings are honest placeholders, still
  invented fenestration on undocumented masses.
- Features (3.5, was 3): Curved SE corner bay with widened arch,
  stepped sanctuary parapet, stone foundation/cornice bands and two
  narrow brick flues read in kind; sign board removed. The recessed
  corner entrance still reads shallow at render scale.
- Materials/color (4): Red-brown brick wall palette with brick texture,
  dark tar roof, pale stone trim/foundation and teal stained-glass
  accent match Section 7 (brick, stone foundation, asphalt roof); flat
  render does not show the texture, judged from the script palette.
- Footprint fit (2): Identity of the church complex at Chestnut/4th is
  not in doubt (point-in-footprint, score 90.0), and extent now nearly
  matches the 40.0 x 35.4 m bbox, but the 1,035.7 m2 ML ring evidently
  absorbs later/undocumented wings around an unresolved notch.
  Following it literally inflates the nominated building; that, not
  modelling quality, keeps this HELD.

Regression/detail check: No regression — regular 5-bay wrap and 6-bay
anteroom rhythms kept, no irregular overlapping openings added, stepped
parapet not a spire/finial, thin flues not capped chimneys, no dormers
or lettering invented. Improvement is real but bounded by the merged
footprint; further rounds should not add detail to the undocumented
wings without new evidence.
