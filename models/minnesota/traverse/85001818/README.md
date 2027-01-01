---
nrhp_ref: '85001818'
name: Chicago, Milwaukee, and St. Paul Depot
state: minnesota
county: traverse
city: Wheaton
address: Broadway Ave. and Front St.
gers_id: 10d944f8-62c4-4457-bb6d-27e5456c2601
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.500197275
lat: 45.804683125
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001818.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001818.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001818
sculpt: sculpt.py
anchor:
  lon: -96.500197275
  lat: 45.804683125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fa28232e002058c04fc35cf7fbe64640cedf8442042058c01b49827005e7464050fd8348062058c01c21a8bf03e7464046a68d34022058c0bbdbab45fae64640fa28232e002058c04fc35cf7fbe64640
  bbox:
  - -96.5003835
  - 45.8045127
  - -96.500011
  - 45.8048535
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 42d69ae4-152a-4e58-8afd-6b0e4bb81f3a
  judge_agent: 2ddef9a0-1e29-43ad-919e-21cee6742eeb
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001818 — Chicago, Milwaukee, and St. Paul Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Circa 1906 one-story woodframe combination depot (standardized Milwaukee Road plan):
long building, tall double-pitched hipped roof, wide overhanging eaves with exposed
rafters, clapboard siding (photos: light above dark wainscot, dark trim), rectangular
6/6 sash, west trackside facade with bay window, two passenger doors with transoms and
two large freight doors (plus later garage door on west freight room); waiting rooms
south, office centre, freight room north; two brick chimneys on the ridge (photos);
museum sign bands south/west. Photos 1 and 3 viewed.

## Match decision

Chosen GERS `10d944f8-62c4-4457-bb6d-27e5456c2601` v1, score 38.8, dist 1.2 m,
area 420.2 m2, sources OpenStreetMap; margin 14.9 over the 760.4 m2 candidate 16.1 m
north (rejected: oversize annex/pole building, farther). 37.3x11.2 m rotated rectangle,
long axis NW-SE, fits the long depot plan beside the former track bed. Identity
confidence high. Anchor = footprint ring vertex-mean, never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.16x37.34 m block (u at 30.8 deg, +v north/freight);
   tall hipped roof over passenger/office south portion, lower hipped roof over freight
   north portion, 0.9-0.95 m eave overhang.
2. Openings: west trackside waiting windows, two passenger doors, freight doors and
   garage door; regular 6/6 rhythm east; south-end windows; north freight door.
3. Refinement: dark wainscot/foundation and trim bands, projecting bay window with hip
   cap, two brick chimneys, eave brackets, sign band (lettering not modelled), steps.

Heights eave 3.6 m / total 7.4 m (chimneys 8.25 m) from one-story form and photo roof
proportion; Overture height null. Palette: cream clapboard, grey-brown shingle roof,
dark brown trim/wainscot (B&W photos; hues inferred). Gaps: exact bay/door positions
along the long facades and the passenger/freight roof break are photo-proportioned, not
dimensioned in the nomination; east elevation rhythm follows the documented pattern.
Mapillary not used - NPS text/photos sufficient.

## Judge reviews

# Judge — 85001818 Chicago, Milwaukee, and St. Paul Depot (Minnesota tranche mn7)

Separate judge agent (not the sculptor), 2027-01-01. Evidence: nomination
Section 7 text and Photos PDF images 1 and 3 in cache-mn7; candidate/stage
renders via `pipeline/render_gltf_png.py`; sculpt.py/README read, not edited.

Scores: 3.5/3/3/2.5/4 = 3.2
Verdict: HELD
Largest discrepancy: The photos' solid dark wainscot, rising about a third of the wall height on every elevation, is missing — the model has only two thin dark pinstripe bands (0–0.32 m and 1.12–1.24 m) with cream wall between, so the depot's strongest colour division does not read at all.
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3 —
failed on mean and materials/color.

## Critique

- Massing/roof (3.5): Long one-story block with a tall hipped roof over the
  passenger/office portion stepping down to a lower hipped roof over the
  north freight room, wide 0.95 m eave overhangs, eave 3.6 m / ridge 7.4 m —
  the roof-dominated silhouette matches photos 1 and 3 and the "tall double
  pitched hipped roof" text. The junction of the two hips is abrupt, and
  the roof planes read plainer than the shingled, rafter-tailed original.
- Openings/bays (3): West trackside waiting windows, two passenger doors,
  two large freight doors plus the later garage door, south-end windows,
  and a regular east rhythm are all present. Defects: the second passenger
  door (west t=0.52, v≈0.75 m) falls inside the projecting bay window's
  span (v −2.5 to 1.1 m) instead of clear of it as in photo 3; the south
  museum sign band (2.55–3.25 m) cuts across the heads of both south
  windows; transoms over the passenger doors and 6/6 sash articulation are
  not distinct; freight/garage doors crowd the north end.
- Features (3): Projecting bay window with cap, two ridge chimneys, eave
  brackets, sign band, and door steps are modelled. The chimneys are the
  weakest feature — dark, narrow, and barely clearing the ridge in the
  render, where the photos show prominent brick stacks with corbelled caps
  standing well above it. Sign lettering is not modelled (band only), and
  the bay cap is a pyramid rather than a hipped cap following the bay plan.
- Materials/color (2.5): Cream clapboard, grey-brown roof, and dark trim are
  reasonable inferences from black-and-white photos, but the missing solid
  dark wainscot (largest discrepancy) removes the documented/photo-evident
  light-over-dark wall division; brick chimneys share the dark-brown accent
  with the trim instead of reading as brick.
- Footprint fit (4): 37.3x11.2 m rotated rectangle, score 38.8, 1.2 m from
  the NRHP point, margin 14.9 over the rejected oversize northern
  neighbour; long axis and size fit the combination-depot plan beside the
  former track bed. Identity confidence high; bay projection and eaves
  correctly sit outside the wall footprint.

## Regression / detail check

Stage 1 → 2 → 3 adds a regular opening rhythm, then wainscot/trim bands,
bay, chimneys, brackets, and sign — no complexity without evidence and no
window-regularity regression (east rhythm stays even; west spacing follows
the photo pattern). Silhouette details checked against photos: two brick
chimneys on the tall roof's ridge (present but undersized, above), no
spire/finial or signage invented beyond the museum sign band, exposed-
rafter eaves represented by brackets only. Pale triangular planes crossing
the roof slopes in the PNG render are painter's-algorithm sorting
artifacts of the render script, not model geometry. Fix round should, in
order: solid dark wainscot to ~1.1 m, move the second passenger door clear
of the bay, raise/widen the brick chimneys, and lift the south sign band
clear of the window heads.
