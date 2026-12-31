---
nrhp_ref: '01001525'
name: Church of St. Hubert the Hunter and Library
state: wyoming
county: Sublette
city: Bondurant
address: US 191/189
gers_id: d4d8f76a-949d-4d9a-8973-9f1179464572
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; complex incomplete: contributing library unmodelled; footprint
  smaller than documented, anchor unverified'
lon: -110.406556325
lat: 43.201459837499996
eave_height_m: 3.6
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001525.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001525.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001525
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; complex incomplete: contributing library unmodelled;
    footprint smaller than documented, anchor unverified'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.406556325
  lat: 43.201459837499996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000009000000e6948098049a5bc0fe42345fca9945406fd4af19059a5bc0eb47d455cb99454014aeec27089a5bc0286cf58bc89945407fac962a079a5bc0593e8166c6994540878c47a9049a5bc05247c7d5c89945404b8b9f6b049a5bc0abc0da62c89945403a26e6b4029a5bc0c82f7205ca994540cfb40e58039a5bc044a74297cb994540e6948098049a5bc0fe42345fca994540
  bbox:
  - -110.4067478
  - 43.2013672
  - -110.4064152
  - 43.2015256
publishable: false
---

# 01001525 - Church of St. Hubert the Hunter and Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures, Mapillary not used. Index/county README are the coordinator's; not
touched here. Status: **PENDING-JUDGE**.

## Evidence

Digitized Text+Photos; Section 7 read, photos viewed (SW front, north, SE side). One-story peeled-log church 1940-41 (saddle notches), originally 64x32 ft, 88x32 ft after 1980 log addition connecting coal shed; green metal roof c.1996 over rolled asphalt; short bell tower, pyramid cap, west end; enclosed projecting gable vestibule west, half-log plank door, 6-light side windows; N+S identical fenestration, 3 sets of paired 6/6 sliding sash; east stained-glass buck-deer window behind altar. Library 30 ft south: 32x16 ft + 14x14 ft ell, log, rolled asphalt.

## Match decision

Top candidate accepted: Overture name 'Church of St. Hubert the Hunter', 1.3 m from NRHP point, score 59.5. Church only modelled; library is a separate footprint (likely the 73.4 m2 ML candidate SE, vs documented ~65 m2 with ell) and NOT modelled (complex flag). Footprint 205 m2 vs documented 88x32 ft = 262 m2 - outline appears to cut the addition/vestibule; model 24x9.6 m inside it.

## Stages

1. Massing: footprint-locked masses + roof form (see sculpt.py STAGE1).
2. Openings/features: doors/windows/identity features (STAGE2).
3. Materials/refinement: trim, bands, palette details (STAGE3). Candidate = stage 3.

## Palette / heights

Weathered brown peeled log (clapboard texture as log courses), green metal roof, concrete foundation. Eave 3.6 m, ridge 6.3 m, pyramid cap 8.7 m, cross 9.7 m (photo proportion).

## Gaps

- Footprint smaller than documented plan; addition junction not distinguishable. Library/picnic shelter/privies unmodelled.

## Stage 5 — judge fix round (2026-12-30, pending re-judge)

Independent judge (stage 3, mean 2.9, HELD; see JUDGE.md) largest
discrepancy: four side window sets vs documented three paired sets, on
a footprint too small for the documented plan, library absent.
Stage-5 fixes, candidate = stage 5 (`rounds/stage-5.gltf`), status
**pending-rejudge** (not self-judged):

- North and south elevations corrected to exactly three sets of paired
  6/6 sliding sash each, identical, with legible pairing and 6-light
  bars (was four single wide windows per side).
- Dimensions reconciled: model follows documented overall 88×32 ft
  (26.6 m incl. vestibule × 9.6 m); Overture outline (205 m² vs
  documented ~262 m²) appears to cut the 1980 addition/vestibule —
  nomination is canonical for form, footprint shortfall and unverified
  anchor recorded here and in sculpt.py, not silently shrunk to fit.
- Bell tower enlarged/raised toward photo proportions (3.2 m square,
  pyramid cap to 9.3 m, cross 10.3 m); roof pitch lowered (ridge
  6.3→6.0 m); peeled-log course bands and alternating saddle-notch log
  ends at all corners; concrete foundation band pronounced; half-log
  plank door grooves; vestibule 6-light side windows.
- East stained-glass window enlarged with leading bars and central
  medallion (buck-deer figure itself not modelled).
- Library (32×16 ft + 14×14 ft ell, ~30 ft south, separate footprint)
  remains unmodelled — coordinator complex decision. Render from SW
  front photo viewpoint: vestibule, plank door, tower, south side.

## Judge reviews

# Independent judge — 01001525 Church of St. Hubert the Hunter and Library (stage 3)

Independent judge, not the sculptor. Judged from Section 7 + nomination
photos in the NPS cache against `render.png` (stage-3 candidate, church
only); sculpt geometry/code not inspected. Shattered window shading is
treated as a render artifact, not scored as geometry. Pass bar (SKILL.md):
mean ≥ 3.5, no category < 3, footprint fit ≥ 3.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 3.5 | One-storey long log church, gable roof, west bell tower with pyramid cap and cross, and projecting vestibule all read; tower is small/short relative to photos and roof pitch/eaves are heavier than the low photo profile. |
| Openings | 2.5 | Render shows four window sets on the side elevation; Section 7 documents three sets of paired 6/6 sliding sash on each of north and south elevations, identical. Paired-sash subdivision is not legible, vestibule door/side windows are not visible from this viewpoint, and the east stained-glass buck-deer window is a narrow dark slit with no deer/stained-glass read. |
| Features | 3.0 | Bell tower, pyramid cap, cross and vestibule are present; saddle-notch log ends are only hinted at one corner and the half-log plank door is unverified in the render. |
| Materials | 3.0 | Weathered brown walls and green metal roof match in hue, but walls read as flat brown panels with no peeled-log courses; foundation is a pale strip rather than concrete. |
| Footprint | 2.5 | Named Overture match near the NRHP point, but footprint (205 m²) is well under the documented 88×32 ft plan (≈262 m²) and appears to cut the 1980 addition/vestibule; anchor unverified. The contributing library 30 ft south is a separate footprint and unmodelled. |

Mean: 2.9 / 5.

Verdict: HELD

Identity flag: Church identity confirmed (Overture name/point proximity);
complex incomplete (library unmodelled) and footprint/anchor unverified.
Not a wrong-building flag.

## Largest discrepancy

Fenestration count and footprint shortfall: four side window sets instead of
the documented three paired sets, on a footprint too small for the documented
88×32 ft church, with the contributing library absent.

## Fixes

1. Correct north and south elevations to exactly three sets of paired 6/6 sliding sash each, identical, with legible pairing; check spacing against photos.
2. Reconcile model length/width with the documented 88×32 ft plan and the Overture outline; document where the footprint cuts the addition/vestibule and verify the anchor.
3. Coordinator decision on modelling the library (32×16 ft + 14×14 ft ell, log, rolled asphalt) as part of the complex.
4. Enlarge/raise the bell tower and pyramid cap toward photo proportions; add peeled-log coursing and saddle-notch ends, concrete foundation, and a legible east stained-glass window.
5. Re-render from the southwest front photo viewpoint showing vestibule, half-log door and tower together.

## Re-judge (stage 5)

Independent critical re-judge, not the sculptor/fixer. Judged against cached
Section 7 text and nomination photo sheet, README stage-5 note, `render.png`,
and `sculpt.py` (to distinguish geometry from render shading). Verified
`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
a08365f8946cda33958106d3eceb4a31378db5225c18428bf4555bc5d18473fb).

Identity flag: CHURCH IDENTITY CONFIRMED / COMPLEX INCOMPLETE — named Overture
match 1.3 m from the NRHP point supports the church, but the contributing
library named in the listing title (32×16 ft + 14×14 ft ell, ~30 ft south,
separate footprint) remains unmodelled, and the anchor is unverified. This is
a materially unresolved completeness issue, not a wrong-building flag, and it
bars a pass on the church component's appearance alone.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 3.0 | Long one-storey nave, projecting west vestibule, gable roof and west tower read, and overall plan now follows the documented 88×32 ft. But the enlarged tower (3.2 m square, walls to 7.6 m, cap 9.3 m, cross 10.3 m against a 6.0 m ridge) now dominates and is bulkier/taller than the short, modest tower in the nomination photos — the stage-3 "too small" fix overshot. |
| Openings | 3.5 | South elevation now shows exactly three paired sets with legible pairing and light bars, matching Section 7's identical north/south fenestration (code confirms three paired 6/6 sets per side); vestibule door and a side window are visible. Deductions: half-log plank door reads as a flat dark panel with a pale square, plank grooves illegible; tower bell openings are oversized glazed 6-light windows rather than small bell openings; east stained-glass buck-deer window is out of view and the deer figure is still not modelled. |
| Features | 3.0 | Pyramid cap, cross, vestibule, entry steps and corner log ends present. Corner saddle-notch ends are now exaggerated protruding blocks (crenellation-like in the render), the exterior sign board above the door is not documented in Section 7 (the quoted sign is interior, over the inner doors), and the buck-deer stained glass remains a generic leading/medallion treatment. |
| Materials | 3.0 | Green metal roof and weathered brown log hue correct; foundation band more pronounced. Walls still read as flat dark-brown panels — the added log-course bands are same-colour and barely legible in the render, so peeled-log coursing is not yet visually established; foundation is a uniform pale band. |
| Footprint | 2.5 | Unchanged shortfall: Overture outline 205 m² vs documented ~262 m² (88×32 ft), apparently cutting the 1980 addition/vestibule. Modelling to the nomination dimensions is the right call and is honestly documented, but the model therefore deliberately overruns its GERS footprint and the anchor remains unverified; library footprint absent entirely. |
| Mean | 3.0 | |

Verdict: HELD

Pass-bar assessment: mean 3.0 < 3.5; Massing, Features and Materials at 3.0
meet the no-category-below-3 floor, but Footprint 2.5 < 3 fails the footprint
requirement outright. Pass bar (mean >=3.5, no category <3, footprint >=3) is
not met.

## Largest remaining discrepancy

Completeness and footprint: a principal named resource — the contributing
library — is absent, and the church model overruns an undersized,
unverified-anchor footprint. Within the church itself, the oversized tower
with glazed bell windows is now the largest form error against the photos.

Improved/regressed vs stage 3 (mean 2.9, HELD): marginally improved overall
(2.9 → 3.0), driven by Openings (2.5 → 3.5); Massing regressed (3.5 → 3.0)
from the tower enlargement; Features, Materials and Footprint unchanged.
Per-prior-fix assessment: (1) three paired sash sets per side — done and
legible, the round's clear win; (2) dimension/footprint reconciliation —
documented honestly and modelled to 88×32 ft, but footprint/anchor themselves
unresolved, so no score gain; (3) library modelling — not done, coordinator
decision still owed; (4) tower enlargement — overshot photo proportions;
log coursing/saddle-notch ends added in code but coursing illegible and ends
exaggerated in render; foundation improved; stained glass enlarged in code
but unverifiable in this render and deer absent; (5) SW-front re-render —
done, vestibule/door/tower/south side all visible.

Regression/detail check: window count, pairing and bay rhythm are now regular
and evidence-based — no irregular/overlapping-opening regression. New detail
defects introduced this round: tower scale and glazed bell openings,
exaggerated corner log-end blocks, and an undocumented exterior sign board.
Silhouette check against photos: cross and pyramid cap correct in kind, tower
too large in degree; roof pitch reduction is consistent with the low photo
profile.

Concrete next fixes (HELD):
1. Coordinator decision: model the library (32×16 ft + 14×14 ft ell, log,
   rolled asphalt, west plank door with projecting-gable stoop, documented
   fenestration) on its own footprint as part of the complex, or record a
   deliberate church-only scope with the incompleteness carried in quality
   metadata — do not pass until resolved.
2. Resolve the footprint: re-check the latest Overture outline for the
   addition/vestibule extent, verify/replace the anchor, and reconcile the
   205 m² outline with the 88×32 ft plan in the index.
3. Shrink/lower the bell tower toward photo proportions (short tower, cap
   modestly above ridge) and replace glazed bell windows with small,
   dark/louvered bell openings.
4. Make peeled-log coursing legible (tonal contrast between courses, not
   same-colour bands) and reduce corner log-end protrusion to realistic
   saddle-notch scale.
5. Remove or evidence the exterior sign board; make the half-log plank door
   read as planks; render the east elevation to verify the stained-glass
   window, and model or explicitly flag the absent buck-deer figure.
