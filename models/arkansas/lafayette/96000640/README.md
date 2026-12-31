---
nrhp_ref: '96000640'
name: First Presbyterian Church
state: arkansas
county: lafayette
city: Stamps
address: Jct. of Market and Church Sts., SW corner
gers_id: 65170874-2e69-4ab0-b98d-68d0f7c0263f
overture_version: 4
status: finished
held_reason: null
lon: -93.49468811
lat: 33.36169707
eave_height_m: 5.2
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000640
sculpt: sculpt.py
anchor:
  lon: -93.49468811
  lat: 33.36169707
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a4833f0da95f57c09c3f5c284fae4040c1e10511a95f57c04fa84cd64dae404044334faea95f57c037667eda4dae4040a96e89b7a95f57c08c4237a04aae40403e8a8400aa5f57c04b81bba24aae4040bb078d05aa5f57c0b76bf8cc48ae404045f70725a75f57c0043752b648ae404010406a13a75f57c090076c184fae4040a4833f0da95f57c09c3f5c284fae4040
  bbox:
  - -93.4947523
  - 33.361594
  - -93.4945725
  - 33.3617907
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: b46910bf-3c5a-4f68-97aa-69ed04917085
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000640 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`stage-5.gltf` (= candidate).
Status held: judge HELD stage-3 (3.5/3/3.5/3/3); stage-5 fix awaiting
independent re-judge.

## Evidence

Section 7 read; photos embedded in the Text PDF viewed (north, east and
northeast exterior views, monumental-window detail, interiors). The separate
Photos PDF returned a 1,924-byte PNG placeholder (not digitized separately),
so evidence is Text PDF text+embedded photos; Mapillary not used.
1905 Gothic Revival single-story wood-frame/weatherboard church on a brick
foundation: main east-west gable sanctuary, intersecting gable forming the
north front elevation, rear shed-roof section south, tall tower at the
northeast corner with north double-leaf entrance and stained-glass transom,
four louvered belfry openings, tall hipped wood-shingle spire. East, north
and west gable ends have central monumental multi-pane stained glass with
diamond gable vents; tall narrow lancets elsewhere; south rear
square-headed windows.

## Match decision

Chosen GERS `65170874-2e69-4ab0-b98d-68d0f7c0263f` v4, score 90.0,
dist 0.0 m (point-in-footprint), area 311.3 m², margin 68.1 over the next
candidate (154.0 m², score 21.9, 18.1 m). Identity confidence high:
16.7×21.7 m L-plan at the SW corner fits front arm + main body + rear shed,
tower at the NE corner of the footprint. Anchor = footprint ring
vertex-mean, never the NRHP point.

## Model / stages / palette / heights

1. Massing: main E-W gable body, intersecting N-S front arm, NE tower with
   pyramidal hipped spire, rear south shed-roof section, all inside the
   footprint bbox.
2. Openings: monumental arched stained glass on north/east/west gables with
   diamond vents, tower entrance/lancet/belfry louvers (N/E/W), side
   lancets, rear square-headed windows and doors.
3. Materials/refinement: brick foundation bands, eave/belfry trim bands,
   spire finial, entrance steps, front eave brackets. Palette white
   weatherboard (clapboard texture), dark shingle roof, dark brick /
   stained-glass accent.
5. Fix round (judge largest discrepancy): cross-gable roofs rebuilt as
   hand-specified planes with exterior gable triangles only (north front
   arm ridge meets the main ridge; no interior triangle poking through
   either roof); rear shed lowered (walls 3.6→3.0 m, roof 5.1→4.2 m at the
   main wall), inset at both ends, plain shed plane with small cheeks so
   it reads subordinate; tower slimmed (3.7×3.95 m → 3.2×3.4 m), belfry
   top 9.8→9.2 m, spire 14.8→13.6 m; monumental north/east/west windows
   given tripartite trim mullions (plus north transom bar and a
   distinguished entrance transom bar); belfry louvers enlarged on all
   four faces; diamond gable vents modelled as diamonds, not discs;
   accent recoloured teal→dark brick brown so the continuous foundation
   (now also under the rear shed) reads brick, windows dark stained glass;
   sign removed, overhangs/steps reduced (extent 17.51×23.43 m →
   16.98×22.85 m vs 16.7×21.7 m footprint bbox; remainder is roof
   overhang and entrance steps).

Heights: eave 5.2 m, sanctuary ridge 8.6 m, belfry top 9.2 m, spire
13.6 m (+finial to 14.0 m), from Section 7 + photo proportion; tower
slimmed/shortened in stage 5 per judge. Overture height 6.33 m is below
ridge/spire and was not used as total.
Gaps/inference: exact junction of intersecting gables and rear-shed extent
inferred from the L footprint; west rear door inferred; transom lettering
not modelled.

## Judge reviews

# Judge — 96000640 First Presbyterian Church, Stamps

Independent judge (did not sculpt). Evidence: nomination Section 7 and
exterior photos embedded in the Text PDF in cache-ar1-2 (north, east and
northeast views, monumental-window detail; separate Photos PDF is a
not-digitized placeholder), candidate.gltf render via
pipeline/render_gltf_png.py, README/sculpt.py for palette and match data.
Scores are massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3.5/3/3.5/3/3 = 3.2
Verdict: HELD
Largest discrepancy: The intersecting-gable roof junction and the full-width rear shed-roof section are unresolved — gable triangles poke through the main/shed roofs in the render and the south shed reads as a second warehouse-like body, whereas the photos show a compact cross-gabled sanctuary with a low, subordinate rear section.
footprintProblem: none

## Critique

- Massing/roof (3.5): The right parts are all present and correctly
  related — main east-west gable sanctuary, intersecting gable forming
  the north front, rear shed-roof section to the south, and the tall
  northeast tower with hipped spire dominating the corner as in the
  photos. Deductions for the messy roof intersections, the oversized
  rear shed (full 16.4 m width, roof rising to 5.1 m), and a tower/spire
  that is chunkier and taller relative to the 5.2 m eave (spire 14.8 m,
  finial to 15.35 m) than the slender tower in the north/east photos.
- Openings/bays (3): Monumental arched stained glass is centred on the
  north, east and west gable ends, tall lancets flank the body, the tower
  has its north entrance and lancet, and the rear has square-headed
  windows, all per Section 7. But the monumental windows are single dark
  arch slabs with none of the tripartite tracery/mullions that dominate
  the photo detail, the four louvered belfry openings barely read in the
  render, and the diamond gable vents are modelled as small discs.
- Features (3.5): Tower, spire finial, belfry sill/cornice bands, eave
  trim, entrance steps and sign board are present; no statue/finial
  confusion and no invented dormers or chimneys. The stained-glass
  transom lettering is (acceptably) not modelled, but the transom itself
  is not distinguished from the double-leaf entrance.
- Materials/color (3): White weatherboard palette with clapboard texture
  and dark shingle roof match the photos/Section 7, and the spire roof
  reads as wood shingle in kind. However the foundation bands use the
  dark teal accent colour, so the documented continuous brick foundation
  renders as a teal stripe rather than brick.
- Footprint fit (3): Point-in-footprint, score 90.0, margin 68.1, and
  the L-plan with tower at the northeast corner fits the SW corner of
  Market and Church. Model extent 17.5 x 23.4 m exceeds the 16.7 x 21.7 m
  footprint bbox (roof overhangs, steps, sign, and a rear shed extending
  west of the main body), so the fit is good in identity but loose in
  outline.

## Regression / detail check

Openings are regular and evenly spaced with no irregular overlapping
shapes; the south lancets above the shed and rear square-headed row keep
a clean rhythm. Silhouette details are correct in kind — hipped spire
with small finial, no cross/statue invented, diamond vents attempted —
but the belfry louvers and diamond vents are too weak to read at map
scale, which is where this building's identity lives. Fix round should
clean up the gable/shed roof intersections, subordinate the rear shed,
give the monumental windows simple tripartite mullions, darken/enlarge
the belfry openings, and make the foundation brick-coloured.

## Final re-judge (stage 5, independent — did not sculpt)

Final scores: 4/4/4/3.5/3.5 = 3.8
Verdict: PASS
Largest discrepancy: Model extent (16.98 x 22.85 m) still exceeds the 16.7 x 21.7 m footprint bbox in depth from roof overhang and entrance steps, and the monumental windows' tripartite mullions simplify the arched tracery in the photo detail — but the stage-3 roof-junction and rear-shed defects are resolved.
footprintProblem: none

Evidence re-checked: Section 7 and exterior photos embedded in the Text
PDF in cache-ar1-2 (north front with tower left of the intersecting
gable, east elevation with lancets, monumental-window detail),
stage-5 candidate render (candidate.gltf = rounds/stage-5.gltf, extent
16.98 x 22.85 m, spire 13.6 m, finial to 14.0 m), README/sculpt.py
palette and match data.

- Massing/roof (4, was 3.5): Cross-gable rebuilt cleanly — north front
  arm ridge meets the main east-west ridge with no gable triangle
  poking through either roof in the render. Rear shed lowered and
  inset now reads as the low subordinate section in the photos, and
  the slimmed tower/spire (3.2 x 3.4 m, 13.6 m) matches the slender
  northeast tower against the 5.2 m eave.
- Openings/bays (4, was 3): Monumental north/east/west windows now
  carry tripartite mullions (north transom bar distinguished), belfry
  louvers enlarged on all four faces, diamond gable vents modelled as
  diamonds, lancets and rear square-headed windows keep a regular
  rhythm per Section 7.
- Features (4, was 3.5): Tower entrance with distinguished transom,
  spire finial, belfry/eave trim bands and entrance steps present;
  sign removed; no dormers, chimneys, cross or statue invented.
  Transom lettering acceptably not modelled.
- Materials/color (3.5, was 3): White weatherboard with clapboard
  texture and dark shingle roof match the photos; the foundation is
  now continuous dark brick brown (including under the rear shed)
  instead of the stage-3 teal stripe. Stained glass reads dark brown
  rather than coloured, a minor simplification at map scale.
- Footprint fit (3.5, was 3): Point-in-footprint, score 90.0, margin
  68.1, L-plan with tower at the northeast corner fits the SW corner
  of Market and Church; extent pulled in from 17.51 x 23.43 m, the
  remaining depth excess being overhang/steps rather than wrong mass.

Regression/detail check: No regression — openings stay regular with no
overlapping shapes, hipped spire with small finial (not a statue/cross),
diamond vents and belfry louvers now read at map scale, which is where
this building's identity lives. Publishable as an honest okay model.
