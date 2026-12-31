---
nrhp_ref: '78002826'
name: Delfelder Schoolhouse
state: wyoming
county: Fremont
city: Riverton
address: N of Riverton off U.S. 26
gers_id: 1bcf1315-93e7-4bab-b26d-e9b216781a5d
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; placement within oversize named outline provisional, anchor
  unverified
footprint_problem: too-big; named footprint 470.3 m2 / 20.1x39.4 m envelope vs documented
  82 ft 5 in x 24 ft 5 in (25.1x7.45 m, ~187 m2)
lon: -108.360869
lat: 43.0836467
eave_height_m: 3.4
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002826.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002826.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002826
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; placement within oversize named outline provisional, anchor
    unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.360869
  lat: 43.0836467
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000009000000d1d2702516175bc03d4272d7b78a4540952ded2f16175bc059219b9aba8a4540f3e1fec819175bc000f03e7dba8a45407031f5a919175bc0517d8c5eb28a4540872b0c361a175bc0d4ff8359b28a4540cff176291a175bc0be6d01fcae8a454065a318c517175bc01ea44c0faf8a4540a692a6e617175bc05b892fc9b78a4540d1d2702516175bc03d4272d7b78a4540
  bbox:
  - -108.3609748
  - 43.0834651
  - -108.3607267
  - 43.0838197
publishable: false
---

# 78002826 - Delfelder Schoolhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, judged HELD 3.0), `stage-5.gltf` (fix round); `candidate.gltf` equals stage 5 (hash-verified, sha256 `af55753f39544c2eb98d7bca2ff45270a6778c31b9af50f8d071258c49551b69`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, west az 180) and visually compared with the 1976 west photo. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **HELD (stage 3), stage-5 PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos fetched 2026-12-30 to shared cache; Section 7 read, photos viewed as contact sheet (1976, Mark Junge: hall from west; interior meeting room looking north). 1920-21 Delfelder Consolidated School / Delfelder Hall, four miles north of Riverton, facing west: large rectangular one-story stuccoed building, documented 82'5" x 24'5", hipped roof intersected at the middle on the west by a cross gable over the main double-door entryway, asbestos shingles, small brick chimney and two metal ridge ventilators, fourteen west window openings and a large transom (boarded up at nomination), small shed-roofed rear (east) addition with a smaller gable-roofed addition attached. Interior: kitchen south, meeting room north.

## Match decision / footprintProblem evidence

Top candidate 1bcf1315 accepted on identity: Overture-named 'Delfelder Schoolhouse' (name-sim 1.00), NRHP point in footprint, dist 0.0 m, score 115. But footprintProblem: **too-big** — 470.3 m2 with a 20.1x39.4 m envelope (an L: ~12 m wide N-S west strip plus a NE block) versus the documented 25.1x7.45 m / ~187 m2 building; the outline evidently merges the hall with yard/additions or is mis-digitised. Model therefore uses the documented dimensions, placed in the footprint's west strip with the west facade toward the footprint's west edge and rear additions east; exact placement within the oversize outline is provisional and flagged for the judge. Anchor (footprint ring vertex-mean) unverified.

## Stages

1 Massing: main hall at documented size, hipped roof, west cross-gable entry bay, shed + gable rear additions. 2 Openings/features: fourteen west windows, double door + transom, end/rear windows, chimney, two ridge ventilators, steps. 3 Materials: ashlar texture, water table/eave band, boarded-window battens, entry trim (judged HELD 3.0: placement in too-big footprint provisional, 14 windows modelled outside the entry bay as dark glazing, roof too steep, cross gable under-modelled).
5 Fix (this round, PENDING-REJUDGE): placement/footprint unchanged and still provisional -- cached evidence and a 2026-12-30 web search gave no aerial/corrected outline that defensibly fixes the west facade line or N-S centring within the 470.3 m2 outline, so no rematch/re-anchor was invented. West elevation rebuilt to the documented count: fourteen openings total (6+6 near-continuous side bands + 2 flanking the double door in the entry bay), all pale flat boarded panels, large transom boarded likewise; dark multi-pane glazing and battens removed. Main roof lowered (eave 3.4 m, ridge 4.9 m); cross gable widened (7.2 m), entry shallowed to 0.45 m, cross-gable roof run east into the main hip in matching roof material. Ashlar replaced with plain stucco, trim bands removed; invented north/south-end and rear windows and rear door removed (rear additions kept as blank massing, sizes still estimated). Chimney/ventilators repositioned on the lowered ridge per the west photo (chimney north of centre, ventilators toward each end).

## Palette / heights

Pale plain stucco, dark asbestos-shingle roof, pale boarded panels, brick chimney. Eave 3.4 m, ridge 4.9 m, cross-gable ridge 4.85 m, chimney 5.9 m, ventilators 5.75 m — photo-estimated; rear addition sizes estimated.

## Gaps / unmodelled complex members

Placement/scale within the too-big named footprint provisional; rear addition sizes/positions estimated (nomination gives no dimensions, no rear photo). Interior not modelled. No Mapillary needed.

## Regression / detail check (stage 5 vs stage 3)
No regression: documented dimensions, hip + cross-gable silhouette and
rear-addition massing retained; window detail simplified from invented
multi-pane glazing to regular flat boarded panels (count now documented
14 total), cross gable enlarged rather than dressed. Largest discrepancy
(placement within the too-big named footprint, anchor unverified) is
unresolved by available evidence and stays HELD pending aerial imagery
or a corrected outline.

## Judge reviews

# Independent Judge — 78002826 Delfelder Schoolhouse (Delfelder Hall), Riverton vicinity

Independent critical judge; I did not sculpt this model. Judged 2026-12-30
from cached evidence only (no new NPS fetch, no Overpass): nomination
Text/Photos in the shared Wyoming NPS cache
(`wyoming-2026-12-30/nps-cache/78002826*`, Section 7 read, photo sheet and
the 1976 west-view photo viewed), `README.md`, `sculpt.py`, and
`render.png`.

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
`766d60c02413f869d93f89f98ec4d46865223536aa92ba48494604b5d110dedc`);
stages 1 and 2 have distinct hashes, so the stage progression is real.

## Evidence and identity

Section 7 is specific: Delfelder Hall, four miles north of Riverton,
facing west, is a "large (82' 5" x 24' 5"), rectangular, one-story,
stuccoed building" with "a hipped roof that is intersected at the middle
on the west side by a cross gable over the main, double-door entryway,"
asbestos shingles on both roofs, "a small brick chimney and two metal
ventilators, the latter located on the ridge," a west elevation with
"fourteen window openings and a large transom, all presently boarded
up," and on the rear (east) "a small shed-roofed addition, to which is
attached a smaller, gable-roofed addition." The west photo confirms the
long low hall, central cross gable, boarded window bands, chimney, and
two mushroom-capped ridge ventilators.

Identity of the footprint is strong — Overture-named "Delfelder
Schoolhouse" (name-sim 1.00), NRHP point inside it, distance 0.0 m,
score 115 — but its geometry is not the documented building.

footprintProblem: `too-big` (single value). The named footprint is
470.3 m² with a 20.1 × 39.4 m envelope versus the documented
25.1 × 7.45 m / ~187 m² hall; the outline evidently merges the hall with
yard/additions or is mis-digitised. The model correctly uses documented
dimensions, but places them in the footprint's west strip with the west
facade toward its west edge; exact placement (and the anchor, the
footprint ring vertex-mean, unverified) within the oversize outline is
provisional. A correctly sized hall in approximately the right place is
not a verified footprint fit.

## Scores

| Category | Score / 5 | Basis |
| --- | ---: | --- |
| Massing | 3.5 | Documented 25.1 × 7.45 m one-story hall, hipped roof, west cross-gable entry bay, shed + gable rear additions all present. But the roof is too tall/steep (eave 3.6 m to ridge 5.7 m over a 7.45 m width) against the photo's low roof, and the cross gable reads as a small applied triangle rather than intersecting the main roof. |
| Openings | 2.5 | Fourteen west windows are modelled 7 + 7 outside the entry bay, but the nomination's fourteen openings on the west elevation, read with the photo, include the two boarded windows flanking the doors inside the cross-gable bay, with fewer in each side band. The model also renders them as dark multi-pane glazed windows; the documented/photographed state is boarded up, reading as pale flat panels. Transom is present but merges with trim into an odd T over the doors. End/rear windows are invented counts. |
| Features | 3.5 | Brick chimney, two ridge ventilators with caps, double door, steps, and rear additions are all present and roughly placed; ventilator/chimney spacing along the ridge is approximate against the photo. |
| Materials | 3.0 | Pale stucco and dark asbestos-shingle roof are the right palette, but the ashlar texture is wrong for stucco, boarded openings should be pale rather than near-black, and the water-table/eave bands are stronger than the photo's plain stucco with a low base line. |
| Footprint | 2.5 | Named identity is certain, but the footprint is ~2.5× the documented area and the model's placement within it is provisional; anchor unverified. Documented dimensions mitigate size, not position. |
| **Mean** | **3.0** | |

## Verdict

**HELD — does not pass.** Ship honest with this quality recorded;
`publishable` should remain false until placement is verified.

Pass bar: mean ≥ 3.5, no category < 3, footprint ≥ 3. This model fails
all three: mean 3.0, Openings and Footprint below 3, footprint 2.5. The
building is recognisable and correctly sized; the too-big footprint's
provisional placement and the west-elevation opening treatment keep it
below the bar.

## Largest discrepancy

Footprint placement: a documented-size hall (25.1 × 7.45 m plus rear
additions) sits provisionally in the west strip of a 470.3 m² named
outline whose envelope is 20.1 × 39.4 m. On the map this can be metres
off in both axes and leaves most of the named footprint unexplained —
the opposite error from filling the outline, but still an unverified
fit, and the anchor inherits the oversize ring's vertex-mean.

## Other discrepancies

- West openings: 14 modelled outside the entry bay vs 14 total on the
  west elevation including the two flanking the doors; side bands in
  the photo are near-continuous boarded panels, not seven discrete
  dark windows per side.
- Boarded state ignored in rendering: dark glazed multi-pane windows
  where nomination and photo show boarded-up openings and transom.
- Roof height/pitch too great; cross gable too small and grey, not
  intersecting the main hipped roof as documented and photographed.
- Entry bay protrudes as a distinct block; in the photo the entry is
  shallow/recessed under the cross gable, with boarded windows either
  side of the doors.
- Rear additions' sizes/positions are estimated (no dimensions, no rear
  photo in the nomination) — honestly flagged in the README, but they
  extend the model ~5.3 m east on guesswork.
- Ashlar wall texture contradicts "stuccoed"; trim bands overstate the
  plain elevations.

## Fixes (in priority order)

1. Verify placement within the too-big footprint against aerial imagery
   or a corrected outline: fix the west facade line and north–south
   centring, then re-derive the anchor from the verified building
   rectangle, not the oversize ring. This is the pass-blocking fix.
2. Rebuild the west elevation to the documented count: fourteen
   openings total including two flanking the double door in the entry
   bay, rendered boarded (pale flat panels) with the large transom
   boarded likewise; remove the dark multi-pane treatment and battens.
3. Lower the main roof toward the photo's pitch and make the cross
   gable genuinely intersect it, with roof material/colour matching the
   main roof; shallow the entry bay.
4. Replace ashlar with plain stucco; soften water-table/eave bands to
   the photo's low base line.
5. Label rear-addition dimensions as estimated in the model metadata
   until a rear photo or measured source is found; check chimney and
   ventilator ridge positions against the west photo.

## Regression / detail check

No stage regression found: stage 1 massing → stage 2 openings/features →
stage 3 materials is monotonic and candidate equals stage 3. Generic
detail check: window detail is over-complicated in the wrong direction —
regular boarded panels have been complicated into multi-pane glazed
windows with battens, while the silhouette-critical cross gable is
under-modelled. Fix the silhouette and boarded panels before adding any
further detail.

## Re-judge (stage 5)

Independent re-judge; I did not sculpt or fix this model. Candidate
verification: `candidate.gltf` is byte-identical to `rounds/stage-5.gltf`
(sha256 `af55753f39544c2eb98d7bca2ff45270a6778c31b9af50f8d071258c49551b69`).

Identity: **building identity strong, placement provisional.** The named
footprint is Delfelder Schoolhouse, and the model uses the documented
25.1 × 7.45 m hall dimensions, but its exact placement within the oversize
named outline and its anchor remain unverified. It must not pass on
appearance while placement is provisional.

footprintProblem: `too-big`

| Category | Score / 5 |
| --- | ---: |
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| **Mean** | **3.4** |

Verdict: **HELD — does not pass.** Pass bar: mean ≥ 3.5, no category < 3,
footprint ≥ 3. This fails mean (3.4) and footprint (2.5), though no
appearance category is below 3. Provisional placement in the too-big
footprint blocks passing.

## Largest remaining discrepancy

Placement within the 470.3 m² named footprint is still unverified: a
documented-size hall sits provisionally in the west strip of a
20.1 × 39.4 m envelope, so on the map it can still be metres off and most
of the named outline remains unexplained. The anchor still derives from
the oversize ring.

Improved / regressed per fix:
- West elevation rebuilt to fourteen openings total (6 + 6 side bands plus
  two flanking the double door), all pale flat boarded panels with boarded
  transom; dark multi-pane glazing and battens removed: **improved** and
  now matches the documented count/state, though the transom reads as a
  narrow strip rather than large and the flanking panels read smaller than
  the side bands in render.
- Main roof lowered (eave 3.4 m, ridge 4.9 m), cross gable widened to
  7.2 m, entry shallowed, cross-gable roof run into the main hip:
  **improved** silhouette against the low west photo.
- Ashlar replaced with plain stucco and trim bands removed: **improved**;
  pale stucco, dark roof, and pale boarded panels now read correctly.
- Invented end/rear windows and rear door removed, rear additions kept as
  blank estimated massing: **improved** honesty, sizes still estimated.
- Chimney north of centre and two ridge ventilators toward each end:
  **improved** placement against the west photo.
- Footprint placement/anchor unchanged: **neither improved nor
  regressed**; still provisional. No appearance fix regressed.

Regression / detail check: no regression from stage 3; documented
dimensions, hip + cross-gable silhouette, and rear-addition massing are
retained. Detail check passes: regular boarded panels are no longer
complicated into multi-pane glazing, and the silhouette-critical cross
gable was enlarged rather than dressed with trim.

Next fixes:
1. Verify west facade line and north–south centring against aerial imagery
   or a corrected outline, then re-derive the anchor from the verified
   building rectangle; this is the pass-blocking fix.
2. Enlarge/clarify the boarded transom toward the documented "large"
   transom and check flanking-panel size against the west photo.
3. Label rear-addition dimensions as estimated until a rear photo or
   measured source is found.
