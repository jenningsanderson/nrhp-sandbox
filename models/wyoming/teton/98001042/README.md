---
nrhp_ref: '98001042'
name: Triangle X Barn
state: wyoming
county: Teton
city: Moose
address: E side of park, N of Shadow Mt.
gers_id: 85cc7cc3-be6c-4bfc-bbfa-449f4b5f46bd
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: provisional
footprint_evidence: top candidate 85cc7cc3-be6c-4bfc-bbfa-449f4b5f46bd v1 unnamed
  (OpenStreetMap, 81.3 m2, score 38.5, 1.5 m from NRHP point) 8.2x10.0 m rectangle;
  nearest footprint only, no name or documented dimensions to corroborate, identity
  provisional
lon: -110.5676102
lat: 43.7647971
eave_height_m: 3.0
total_height_m: 7.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001042
sculpt: sculpt.py
anchor:
  lon: -110.5676102
  lat: 43.7647971
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 010300000001000000050000009a023ee452a45bc090ce0a56e6e145409f2f078b54a45bc0788c3c5ae6e14540bd8dcd8e54a45bc06284f068e3e14540b86004e852a45bc07ac6be64e3e145409a023ee452a45bc090ce0a56e6e14540
  bbox:
  - -110.567661
  - 43.764752
  - -110.5675593
  - 43.7648423
publishable: false
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001042 - Triangle X Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` and `rounds/stage-5.gltf`, byte-identical sha256 `4c51de5b33fd052c3e59c95af803044f4e843edef5a865e85514bd3a139892e8`; rounds/stage-1..3 preserved untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, camera SW = nomination view to NE, south gable + west side; north-gable view also rendered and checked: double door, loft door, ladder) and visually compared with the nomination photos, re-viewed for stage 5. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **STAGE 5 PENDING RE-JUDGE** (stage-3 judge mean 2.70, footprint fit 2.0, provisional match held), publishable false.

## Evidence (nomination Section 7 + continuation read; photos viewed)

Text+Photos fetched cache-first sequentially with pauses to the shared Wyoming NPS cache 2026-12-31 (200, no 429); Section 7 and continuation read, photos viewed (view to NE, view to SW, log-notching detail). One-and-one-half story log barn (1928), rectangular footprint on stone-pier/log foundation; first ten dovetailed log courses reused from John Fee's homestead cabin, six square-notched half-story courses with cobble-and-cement daubing and lath stops; random-width vertical planks painted red clad the gable ends; unpainted vertical planks cover the steep gable roof, large hay hood extending beyond the south gable peak. South front: centered vertical-plank door flanked by windows (east six-light fixed sash, west glazing removed), substantial bottom-hinged hay door centered in the half-story beneath the hood. North: centered double-leaf door and half-height side-hinged half-story door reached by a milled-lumber ladder nailed to the exterior wall. No east/west features; corral system south/east is a site feature, not modelled. Doors vertical-plank/interior-brace with milled-lumber trim and original iron hardware; lath/pole window trim.

## Match decision / footprint_problem evidence

`wyoming-matches.json` records[98001042] top candidate `85cc7cc3-be6c-4bfc-bbfa-449f4b5f46bd` v1 unnamed (OpenStreetMap, 81.3 m2, score 38.5, 1.5 m from NRHP point), an 8.2x10.0 m rectangle whose long axis runs N-S, matching the nomination's south/north gable-end arrangement. But there is no name, address, or documented dimension to corroborate identity, and several similar ranch outbuildings sit within 25 m, so the match is nearest-footprint only. footprint_problem: `provisional` (single allowed value). Anchor is the footprint ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: log block to 3.3 m eave, steep gable roof ridge N-S to 6.9 m with red plank gable ends, hay hood projecting beyond the south peak. 2 Openings/features: south plank door with braces, flanking windows, red bottom-hinged hay door; north double-leaf door, half-height loft door, exterior ladder; east/west blank. 3 Materials: log coursing lines, protruding alternating corner log ends, red gable plank strips, stone piers, milled door trim, east-window six-light muntins, hay-door hinge bar. 4 Judge gate: mean 2.70 held (massing 3.0, openings 3.0, features 2.5, materials 3.0, footprint 2.0); provisional identity the gating defect, hay hood/door undersized, roof too squat, south windows too regular, logs too dark. 5 Fix: identity NOT rematched -- FOOTPRINTS/anchor preserved exactly, `provisional` and anchor-unverified stand until corroborated beyond nearest footprint; roof steepened (eave 3.3 to 3.0 m, ridge 6.9 to 7.4 m, rise now clearly exceeding wall height); hay hood rebuilt as the documented large OPEN hood -- roof planes extended 1.7 m beyond the south peak on diagonal struts, no infill; hay door enlarged to a legible pale weathered-plank panel (2.0 x 2.6 m) with dark plank joints, red frame and heavy bottom hinge bar against the red gable; south windows shrunk and differentiated (east small six-light sash, west unglazed dark opening with diagonal loose board); logs lightened to weathered grey-brown, gable plank joints subdued, alternating corner log ends enlarged to 0.48 m projection. Render (SW) viewed: steep roof, open hood, pale hay door, differentiated windows read against photo 1; north render verified.

## Palette / heights

Weathered grey-brown log walls (clapboard texture carries coursing), grey-brown plank roof, red gable planks per Section 7, pale weathered hay-door planks/milled trim/stone piers. No documented dimensions: outline 8.2x10.0 m, eave 3.0 m and ridge 7.4 m (hood top 7.55 m) estimated from photos (1.5 story, steep roof).

## Gaps / unmodelled complex members

Single-building listing; corral not modelled. Dovetail vs square-notch distinction and cobble daubing abstracted to coursing/corner ends; west window glazing loss not separately modelled; identity provisional as above -- stage 5 deliberately did not rematch, so footprint fit remains capped below the pass bar until the coordinator corroborates or reassigns the match. No Mapillary used; NPS photos sufficient.

## Judge reviews

# 98001042 — Triangle X Barn — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 + continuation and photos in the Wyoming NPS cache
(south front view to NE, north view to SW, log-notching detail), and compared
`render.png` (SW: south gable + west side) against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`38d625e34baf4510762561819fe97330f397315fb8770d4fd7886a691dc51b96`, both).
`sculpt.py` `FOOTPRINTS` carries `85cc7cc3-be6c-4bfc-bbfa-449f4b5f46bd` v1.
footprintProblem: `provisional` (unsure-match, nearest footprint only).

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.70** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+). A provisional match cannot pass
on component scores alone: footprint fit stays <3 until identity is
corroborated beyond nearest-footprint.**

## Evidence / largest fixes

1. **Provisional identity is the gating defect (largest fix).** Unnamed
   81.3 m² / 8.2×10.0 m rectangle, 1.5 m from the NRHP point, score 38.5,
   with similar ranch outbuildings within 25 m and no name, address, or
   documented dimensions to corroborate. Long axis N–S is consistent with
   the south/north gable arrangement, but that is not identification.
   Corroborate (site plan, imagery, ranch layout) or rematch; keep anchor
   unverified and `provisional` flagged until then.
2. **Hay hood / hay door — the south identity is undersized.** Text/photos:
   *large* hay hood extending beyond the south gable peak, substantial
   bottom-hinged hay door centred in the half-story beneath it. In the
   render the hood is a small flap at the eave and the hay door reads as
   two thin red bars on the red gable. Enlarge hood projection/depth and
   make the hay door a legible plank panel with hinge bar.
3. **Roof pitch / proportions too squat.** Photo roof rise clearly exceeds
   the log wall height (steep plank roof, 1½ story); model eave 3.3 m /
   ridge 6.95 m over the 8.2 m span reads lower and the log block taller
   by comparison. Steepen roof and/or lower eave against the photo
   proportions; keep east/west elevations blank (correct in render).
4. **South openings too regular.** Documented: centred plank door, east
   six-light fixed sash, west window with glazing removed, lath/pole trim.
   Render shows two matching four-light windows flanking the door.
   Differentiate east (six-light) from west (unglazed opening) and shrink
   window size toward the small photo openings.
5. **Materials:** red vertical-plank gable (correct per text), log coursing
   and corner ends present, but walls are uniform dark brown vs weathered
   grey-brown logs in the photos, gable strips read as grey timber framing
   rather than plank joints, and corner ends are small/regular vs the
   dovetail/square-notch detail photo. Lighten/weather logs, subdue gable
   strips, enlarge alternating corner ends. North double-leaf door,
   half-height loft door and exterior ladder are not verifiable from this
   render — re-render north and check.

---

# 98001042 — Triangle X Barn — Independent Stage-5 Re-judge

Independent critical re-judge (did not sculpt). Read repo `SKILL.md`, building
`README.md`, prior stage-3 judge above, nomination Section 7 + continuation
and photos in the Wyoming NPS cache (south front view to NE, north view to
SW, log-notching detail), and compared `render.png` (SW: south gable + west
side) against them.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`4c51de5b33fd052c3e59c95af803044f4e843edef5a865e85514bd3a139892e8`, both).
`sculpt.py` `FOOTPRINTS` carries `85cc7cc3-be6c-4bfc-bbfa-449f4b5f46bd` v1,
unchanged. footprintProblem: `provisional` (unsure-match, nearest footprint
only).

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.90** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate. Provisional identity gates pass regardless
of component scores: footprint fit stays 2.0 until identity is corroborated
beyond nearest-footprint.**

## Evidence / largest fixes

1. **Provisional identity still the gating defect (largest fix, unchanged).**
   Stage 5 correctly did not rematch, but nothing corroborates the unnamed
   81.3 m² / 8.2×10.0 m rectangle (1.5 m from NRHP point, score 38.5, similar
   ranch outbuildings within 25 m) as this barn. Corroborate via site plan /
   ranch layout / imagery or rematch; keep anchor unverified and
   `provisional` flagged until then. No geometry fix can lift this.
2. **Massing improved, no regression.** Roof is now properly steep (rise
   exceeds log-wall height, as in the south photo), eave lowered, and the hay
   hood is a large open extension beyond the south peak rather than the
   stage-3 flap. East/west elevations remain correctly blank. Hood diagonal
   struts do not read in the render.
3. **Hay door legible but wrong shape.** The pale plank panel now reads
   against the red gable, but it fills the gable centre as a tall narrow
   slatted strip running toward the peak, where the photo/text show a
   substantial rectangular bottom-hinged door centred in the half-story
   beneath the hood, with red plank gable visible around it. Widen/shorten
   to a rectangle, keep the heavy bottom hinge bar legible.
4. **South openings differentiated (fix landed), still crude.** East small
   six-light sash vs west unglazed opening with diagonal board is the right
   distinction and sizes are closer to the photo; the west pale frame/board
   is over-prominent and the centred door's red braces are not documented
   (vertical-plank/interior-brace doors, milled trim). North double-leaf
   door, half-height loft door and exterior ladder are not verifiable from
   this SW render — include a north render in the package.
5. **Materials closer, still flat.** Logs lightened toward weathered
   grey-brown and red gable planks are correct per Section 7, but coursing
   is uniform thin striping (no dovetail-vs-square-notch or cobble-daubing
   distinction), corner log ends remain small regular teeth vs the notching
   detail photo, and the plank roof is a uniform grey slab with no vertical
   plank reading. Stone-pier foundation barely reads.
