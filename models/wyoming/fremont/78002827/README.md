---
nrhp_ref: '78002827'
name: Riverton Railroad Depot
state: wyoming
county: Fremont
city: Riverton
address: 1st and Main Sts.
gers_id: 3ed89127-b141-479e-b25c-d345e19e2370
status: held
held_reason: pending independent judge; placement/inset within oversize outline unverified
footprint_problem: too-big
lon: -108.390769
lat: 43.0241664
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002827.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002827.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002827
sculpt: sculpt.py
anchor:
  lon: -108.390769
  lat: 43.0241664
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000d0000005633219c05195bc02b3bb31314834540e68013c003195bc0c77b7a1112834540e008f76f03195bc0a9ec05b0128345406a62cb3c03195bc04a88a87812834540a19e3e02ff185bc0fe5b6ed51a83454024c2757bff185bc0b11a4b581b83454018a42ab7fe185bc0df98afdc1c83454065975e5100195bc06d7b71981e834540b1e31afa02195bc0e11ae956198345406979d44e03195bc040ad58b2198345408d4c1b6904195bc0a1038184178345402299c40f04195bc0c5f30824178345405633219c05195bc02b3bb31314834540
  bbox:
  - -108.3909674
  - 43.0239889
  - -108.3905466
  - 43.0243712
publishable: false
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: pending independent judge; placement/inset within oversize outline
    unverified
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002827 - Riverton Railroad Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, judged HELD 3.0), `stage-5.gltf` (judge fix; no stage-4); `candidate.gltf` byte-identical to stage 5 (hash-verified, sha256 `949ecc488828a405a7596c3ab3aa4b4aad8c18cef581c45b7832f6e48b7abd19`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, az 175, west long face) and visually compared with 1976 Photos 1-3. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **HELD (stage 3), stage-5 PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed as contact sheet (1976 Mark Junge: view from southwest, from north/west face, from southeast, interior). 1906-07 Chicago & North Western depot east of and paralleling the tracks: one-story frame, drop siding, documented 140 ft x 22'4", rectangular clerk's-office projection midway on west face, two shed-roofed bathroom additions on east face, open wooden porch on south face returning along east, steeply gabled asphalt-shingle roof, four corbelled brick interior chimneys on the ridge, cross gable midway on west roof, large overhangs on triangular wooden eave brackets, 2/2 double-hung windows with wood casings, four-panel doors with transoms on west/south/east, brick-paved platform 10 ft wide extending the west face.

## Match decision / footprintProblem evidence

Top candidate 3ed89127 accepted: Overture-named 'The Depot', dist 8.1 m, elongated outline 44.3 x 14.8 m in local frame (53.3 deg) with west mid bump (clerk projection) and east strip (porch) matching the nomination plan. footprintProblem: **too-big** — 564.8 m2 vs documented walls 42.7 x 6.8 m (290 m2); footprint evidently includes platform/porch/overhangs, so walls are modelled at documented width rooted inside it, platform and porch modelled explicitly. Anchor = ring vertex-mean, unverified. **Wall inset recorded explicitly (stage 5):** walls u -19.2..23.5 (42.7 m) x v -3.4..3.4 (6.8 m) inside outline u -20.0..24.3 x v -7.4..7.4; west platform extends to v=6.5 (3.1 m = documented 10 ft), east porch return to v=-6.8, roof overhangs to v≈±4.9 — i.e. modelled cross-span ≈13.3 m within the 14.8 m outline, margins ≈0.8 m (ends) / 0.9 m (west) / 0.6 m (east). This is a recorded estimate, NOT a verified placement; footprintProblem `too-big` kept, walls not stretched.

## Stages

1 Massing: main block + steep gable with 1.5 m overhangs, cross-gabled clerk projection, east shed projections, south/east porch decks+roofs, west platform. 2 Openings/features: west/east 2/2 windows, transom doors, gable windows, four ridge chimneys, porch columns. 3 Materials: eave brackets both sides, eave trim, dark base, RIVERTON sign board on clerk projection (judged HELD 3.0).
5 Fix (PENDING-REJUDGE): eave brackets rebuilt as large pale **triangular prisms** (vertical leg on wall, top leg under the 1.5 m overhang, diagonal hypotenuse) on both eaves and both gable ends, sized from Photos 1/3; four chimneys rebuilt taller (stack to 8.45 m, two corbel steps, cap and pot to 9.05 m, was 8.35 m stubs); doors split into leaf (to 2.55 m) + legible transom above on west/south/east; pale vertical window casings added flanking west/east windows; west platform given wall-brown brick reading distinct from the dark base; RIVERTON sign board given placeholder letter strokes (8, unlettered-text placeholder, not real lettering); wall length corrected to documented 42.7 m and inset recorded above. East bathroom sheds (two 5 m blocks) and porch-return length remain **estimates** — undimensioned in Section 7. Render viewed: triangular brackets, tall corbelled chimneys and casing rhythm read along the west face as in Photo 1/2 (render pale-washes the dark siding; glTF wall factor is dark brown-grey).

## Palette / heights

Dark brown-grey drop siding (B&W photos; colour provisional), dark asphalt roof, cream trim/brackets/casings, dark sash, brown brick platform. Eave 3.6 m, ridge 7.4 m, chimneys to 9.05 m — photo-estimated against documented plan.

## Gaps

Siding colour unconfirmed (monochrome photos); sign lettering is placeholder strokes only; placement/inset unverified (largest discrepancy); bathroom-shed and porch-return dimensions estimated; interior and platform brick pattern simplified. No Mapillary needed (NPS sufficient).

## Regression / detail check (stage 5 vs stage 3)
No documented form removed or shrunk; detail added only where evidenced (triangular brackets, corbelled chimneys, transoms, casings). Regular tall windows unchanged, not over-complicated. Silhouette: brackets/chimneys now match Photos 1/3; no invented silhouette. Largest discrepancy remains unverified placement inside the too-big outline, honestly flagged.

## Judge reviews

# Judge review — 78002827 Riverton Railroad Depot (stage 3)

Independent critical judge: a separate agent who did not sculpt this model
(not the sculptor, not a same-agent second pass), 2026-12-30. Judged against
the cached nomination Section 7 text and photos in the shared Wyoming NPS
cache, plus README.md, sculpt.py, render.png, and rounds/. No NPS fetch was
needed (cache-first evidence was present); no Overpass used. Judge touched
only this JUDGE.md.

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
e3eb732a9d0f7505d809692f3e9873639bd05681e990ea617f1c3bd63288d62c for both).

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule noted: HELD means below the bar and needing another fix round, not
withheld. An oversize footprint with an unverified anchor/inset is not
passed on appearance alone.

## Scores (0-5)

| Massing | Openings | Features | Materials | Footprint | Mean |
|---:|---:|---:|---:|---:|---:|
| 3.5 | 3.0 | 3.0 | 3.0 | 2.5 | 3.00 |

**Verdict: HELD** — mean 3.00 < 3.5 and footprint 2.5 < 3.

## Evidence summary

Section 7 (read in cache): one-story frame depot east of and paralleling the
Chicago & North Western tracks, drop siding, documented 140 ft x 22'4"
(42.7 x 6.8 m), rectangular clerk's-office projection midway on the west
face, two shed-roofed bathroom additions on the east face, open wooden
porch on the south face returning along part of the east face, steeply
gabled asphalt-shingle roof, four corbelled brick interior chimneys centred
on the ridge, cross gable midway on the west roof, large overhangs on
triangular wooden eave brackets, 2/2 double-hung windows with wood casings,
four-panel doors with transoms on west/south/east, brick-paved platform
10 ft wide extending the length of the west face.

Photos (1976, Mark Junge; contact sheet viewed): Photo 1 from southwest —
long dark-sided depot, steep roof, south gable with tall window, south
porch, tall brick ridge chimneys, large pale triangular eave brackets,
tall narrow windows with pale casings. Photo 2 from north along the west
(track) face — clerk projection with its own gable and a RIVERTON sign,
brick platform edge in the foreground. Photo 3 from southeast — south/east
porch return with slender columns, gable brackets, chimneys. Photo 4 is
interior. All photos are black-and-white, so siding colour is provisional.

Model/render: SW render shows the long steep-gabled block (42.4 x 6.8 m in
sculpt.py, eave 3.6 m, ridge 7.4 m), cross-gabled west clerk projection,
south/east porch, west platform slab, four ridge chimneys and a regular
tall-window rhythm. The pale wall wash in render.png is a render artefact:
the glTF/sculpt wall factor is dark brown-grey (0.32, 0.26, 0.22) with a
clapboard texture, scored as such, not as the washed render colour.

## Identity flag

CONFIRMED building, UNVERIFIED placement. The Overture footprint is named
'The Depot', 8.1 m from the NRHP point, elongated with a west mid bump and
east strip matching the nomination plan — identity is not in doubt. But the
anchor is the footprint ring vertex-mean, `verified: false`, and where the
documented-width walls sit inside the oversize outline is estimated, not
surveyed. Identity confidence does not cure footprint fit.

footprintProblem: `too-big`

That is the single allowed value recorded for this building. Evidence:
564.8 m2 outline, 44.3 x 14.8 m, against documented walls 42.7 x 6.8 m
(~290 m2). The outline evidently takes in the west platform, east porch and
large roof overhangs; the model correctly refuses to stretch the walls to
fill it and instead models walls at documented width with platform/porch
explicit (modelled cross-span ~13.3 m including platform and east porch).
That is honest handling, but the exact inset of the walls within the
14.8 m outline — and therefore the model's true position/orientation error
on the map — is unverified, so footprint fit stays below 3 however good
the silhouette looks.

## Largest discrepancy

Footprint/anchor, not silhouette: a ~1.9x-oversize outline (564.8 m2 vs
~290 m2 of documented walls) with an unverified ring-mean anchor and an
estimated wall inset. The depot could sit metres from its true position
inside that outline and nothing in the render would show it. Until the
inset is verified against the platform/porch edges, a corrected/split
Overture footprint, or surveyed/photo corners, this cannot pass — passing
it on appearance would certify a placement nobody has checked.

## Other discrepancies

- Eave brackets are plain trim boxes, barely legible in the render; the
  photos' large pale triangular brackets are a defining depot feature and
  should read at map scale.
- The four chimneys are small dark accent stubs (0.75 m wide, to 8.35 m);
  the photos show taller corbelled brick stacks. Brick material/colour is
  not distinguished, and the brick platform is likewise a dark accent slab
  with no brick reading.
- Doors render as single dark leaves: the four-panel + transom division
  documented on west/south/east is not legible, and window casings lack the
  pale contrast the photos show against dark siding (partly render wash,
  partly missing trim geometry).
- The RIVERTON sign is an unlettered board on the clerk projection;
  acceptable as a placeholder, but it currently reads as a blank trim band.
- East bathroom shed projections (two 5 m blocks) and porch-return length
  are plausible but undimensioned in Section 7; their positions/sizes are
  estimates and should be labelled as such.
- Siding colour is provisional from monochrome photos (README states this
  honestly); dark brown-grey is a reasonable placeholder, not evidence.

## Fixes for next round (in order)

1. Verify placement: pin the documented 42.7 x 6.8 m walls, 10 ft west
   platform and east porch return to the outline edges (or a corrected/
   split footprint / surveyed corners) and record the inset explicitly;
   keep footprintProblem `too-big` until then. Do not stretch walls.
2. Make the triangular eave brackets actually triangular and pale, sized
   from Photo 1/3, on both eaves and the gable ends.
3. Rebuild the four chimneys as taller corbelled brick stacks; give the
   west platform a brick reading distinct from the dark base.
4. Split doors into leaf + transom and add pale window casings so the
   documented openings read against the dark siding.
5. Letter or clearly placeholder the RIVERTON sign; label the estimated
   bathroom-shed/porch-return dimensions as estimates in the README.

## Regression / detail check

Stage 1 (massing) -> stage 2 (openings/chimneys/columns) -> stage 3
(brackets, eave trim, dark base, sign board) compared via sculpt.py build
stages, rounds/ file growth and render.png; candidate = stage 3
(hash-verified above). No geometric regression: stage 3 only adds detail,
nothing documented was removed or shrunk. Detail check: the stage-3
additions are the weakest part — box brackets instead of triangular ones,
an unlettered sign board and a dark base band add complexity without yet
adding the documented silhouette detail (brackets, corbelled chimneys).
No invented elements beyond the estimated shed/porch dimensions noted
above; no statue/finial/dormer-type silhouette errors. Regular windows
were not over-complicated. The model is a recognisable Riverton depot;
it is held on placement verification and feature legibility, not identity.

## Re-judge (stage 5)

Independent re-judge, 2026-12-30: separate agent who did not sculpt or fix
this model. Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`949ecc488828a405a7596c3ab3aa4b4aad8c18cef581c45b7832f6e48b7abd19` for both,
`cmp` clean). Judged from README evidence, sculpt.py, render.png and the
stage-3 review above; judge touched only this JUDGE.md.

Identity: CONFIRMED building ('The Depot', west clerk bump / east strip
matching the nomination plan), UNVERIFIED placement — recorded wall inset
is an estimate, anchor `verified: false`.

footprintProblem: `too-big` — the single allowed value. 564.8 m2 /
44.3 x 14.8 m outline vs documented 42.7 x 6.8 m walls; walls correctly
not stretched, platform/porch modelled explicitly, modelled cross-span
~13.3 m inside the outline, but inset/anchor remain unverified, so this
is not passed on appearance.

| Massing | Openings | Features | Materials | Footprint | Mean |
|---:|---:|---:|---:|---:|---:|
| 3.5 | 3.5 | 3.5 | 3.0 | 2.5 | 3.20 |

**Verdict: HELD** — pass bar is mean >= 3.5, no category < 3, footprint
>= 3; mean 3.20 < 3.5 and footprint 2.5 < 3 (ship-everything: held for
another round, not withheld).

Per-fix regression/detail check (stage 5 vs stage 3): triangular pale
eave/gable brackets now actually triangular and legible along the west
face in the render — no regression, documented silhouette restored;
four chimneys taller with two corbel steps, cap and pot to 9.05 m —
better silhouette, but stacks are dark accent material, brick reading
still weak; doors now leaf + transom above (to ~3.05 m) on west/south/
east and pale casings flank west/east windows — openings read, regular
tall windows not over-complicated; west platform in wall-brown distinct
from dark base, but same material as siding, brick pattern still absent;
RIVERTON sign placeholder strokes honestly labelled, not lettering;
wall length corrected to documented 42.7 m with inset recorded — a
record, not a verification. No documented form removed, no invented
silhouette added; east bathroom sheds and porch-return length remain
labelled estimates.

## Largest remaining discrepancy

Unverified placement inside the ~1.9x-oversize outline: the recorded
inset (walls u -19.2..23.5, v -3.4..3.4; platform to v=6.5, porch return
to v=-6.8) is internally consistent with the documented plan but pinned
to nothing surveyed, so true position/orientation error on the map is
unknown and invisible in the render.

Next: (1) verify placement against platform/porch outline edges, a
corrected/split footprint, or surveyed/photo corners, and verify the
anchor — until then footprint stays < 3 however good the depot looks;
(2) give chimneys/platform a real brick material distinct from accent/
siding; (3) confirm siding colour from a colour source if one exists.
