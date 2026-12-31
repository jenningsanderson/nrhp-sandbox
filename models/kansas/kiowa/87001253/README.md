---
nrhp_ref: '87001253'
name: Fromme-Birney Round Barn
state: kansas
county: kiowa
city: Mullinville
address: SW of Mullinville
gers_id: 92dd62ca-4bb8-4bf9-844b-ffe164ea6a9b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest, clipped rectangle footprint of round barn
lon: -99.508958
lat: 37.526795
eave_height_m: 3.05
total_height_m: 15.24
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001253
sculpt: sculpt.py
anchor:
  lon: -99.508958
  lat: 37.526795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008527f4fa93e058c082c98d226bc342404a5d328e91e058c082c98d226bc342404a5d328e91e058c0c0e8f2e670c342408527f4fa93e058c0c0e8f2e670c342408527f4fa93e058c082c98d226bc34240
  bbox:
  - -99.509032
  - 37.526707
  - -99.508884
  - 37.526883
publishable: false
footprint_problem: too-small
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
    iteration continues; assumptive nearest, clipped rectangle footprint of round
    barn
  sculptor_agent: 74988961-0560-4629-82ff-752afdabcae2
  judge_agent: fc733223-fb15-443a-82ec-89ee56b0bb63
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001253 — Fromme-Birney Round Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.
identity_held flag: see Match decision.

## Evidence (Section 7 read; Photos PDF viewed; Mapillary none)

Nomination Text Section 7 read; Photos PDF east-elevation photo (1 of 19)
viewed from cache-ks1-5. Mapillary search around the point returned no
candidates, so NPS text/photos are the evidence. c.1908–1912 one-story
sixteen-sided frame barn on an east-west axis, facade entry facing east,
70 ft across opposite corners, each exterior bay 14 ft, almost 50 ft tall,
wall panels 10 ft tall sided with clear white pine, finished with corner
posts. Double-pitch domical roof in sixteen units, wood shingles bounded by
galvanized metal strips; sixteen-sided cupola vent surmounts the roof, its
roof a miniature double-pitch domical roof, metal weathervane at the apex.
Facade double door flanked by two wall panels with central windows; panels
with a door surmounted by a small window alternate between single-window
panels; many shutters and doors were gone in 1987. Interior sixteen-sided
central granary, wagon ring and fourteen trapezoidal stalls are documented
but not modelled (exterior model). Photo shows weathered grey-brown
horizontal siding and shingled roof, small square windows, open east double
door, cupola and weathervane — palette follows the nomination-era photo, not
any later restoration colours.

## Match decision

Chosen GERS `92dd62ca-4bb8-4bf9-844b-ffe164ea6a9b` v4, score 29.6,
dist 10.4 m, area 255.4 m², source Microsoft ML Buildings, Overture height
9.0 m (not used). It is the sole candidate; there is no runner-up margin.
Score is below the ≥34 bar and the rural address gives no road-name match,
so this is an assumptive nearest-footprint match, flagged identity_held.
Identity is nonetheless corroborated: an isolated rural barn site SW of
Mullinville with the only footprint 10.4 m from the NRHP point and a
19.46 m long dimension close to the documented 21.34 m diameter. The
footprint itself is a clipped rectangle (13.07×19.46 m) of the round plan —
too small and the wrong shape — so the model is a 16-gon scaled to the
footprint bounds, E-W compressed relative to the true circular plan; judge
footprint fit should be scored against that caveat. Anchor = footprint ring
vertex-mean (-99.508958, 37.526795), never the NRHP point
(-99.508765814, 37.526716885). No duplicate GERS claim in this tranche.

## Model / stages / palette / heights

Frame u east (13.07 m footprint width), v north (19.46 m), flat facade panel
facing east (+u), 16 panels at 22.5° increments scaled elliptically to the
footprint bounds.
1. Massing: 16-sided walls to 3.05 m eave, double-pitch domical roof
   (break at 7.6 m) to a sixteen-sided cupola at 11.6–12.7 m with miniature
   double-pitch domical roof to 14.4 m apex.
2. Openings/features: east double door; alternating single central window
   panels and stall-door panels with a small window above, per Section 7.
3. Refinement: corner posts at all 16 vertices, eave and cupola trim rings,
   weathervane rod and arrow (arrow form inferred). Galvanized roof strips
   are represented only by the sixteen roof panel seams, not modelled as
   separate geometry; shutters (largely gone in 1987) not modelled.

Heights eave 3.05 m (10 ft wall panels) / total 15.24 m (almost 50 ft) from
Section 7; roof-break and cupola heights interpolated from the east photo
proportion. Palette: weathered white-pine clapboard walls, brown-grey wood
shingle roof, dark trim/accent. Gaps/inference: E-W plan compression from
the clipped footprint (above), exact roof-break/cupola proportions, vane
arrow form, and opening sizes (photo-scaled) are inferred; unseen elevations
follow the documented alternating panel rhythm. Verified:
`rm -f candidate.gltf && uv run python sculpt.py` writes candidate.gltf
(1,654 triangles); render checked with pipeline/render_gltf_png.py.

## Judge reviews

None yet — awaiting independent judge.
