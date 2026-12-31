---
nrhp_ref: '82004333'
name: Brooks Lake Lodge
state: wyoming
county: Fremont
city: Dubois
address: Lower Brooks Lake-Shoshone National Forest
gers_id: 229f01e4-ba9f-4700-89c5-cabf1ebe2af4
status: held
held_reason: pending independent judge; complex-partial 4-of-11 contributing; ancillary
  unidentified, merged outline, anchor unverified
footprint_problem: one-of-several
lon: -110.0075464
lat: 43.7474983
eave_height_m: 5.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004333
sculpt: sculpt.py
anchor:
  lon: -110.0075464
  lat: 43.7474983
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000190000005828887082805bc026f26e76b5df4540c2908b2084805bc0410466cfafdf4540b27389d981805bc0597a7e62aedf454029d8351081805bc0c929f004b1df4540848bcba77d805bc0777984e4aedf454071d2ea9a7f805bc03341c351a8df454049731a587d805bc00af65fe7a6df454085d9ba8a7b805bc060b3b7efacdf454051e6d5ef78805bc00283a44fabdf4540271f717e79805bc0b5334c6da9df45405dae34df77805bc00ff5166aa8df4540cf3b044477805bc0d8ef8975aadf4540943df83f76805bc0a380a3d3a9df4540ed88f9a875805bc037c478cdabdf4540ac7fc63b76805bc0d8176426acdf4540fff3ead275805bc01eaa8482addf4540fea5fbef77805bc041c2e6d2aedf45408184173378805bc0eeaf1ef7addf4540ebd275977a805bc0e271f673afdf45407aa702ee79805bc004560e2db2df4540615c60457c805bc057f20c75b3df45407ece93217d805bc0f3d6af2ab1df454089fa134b80805bc0aa66310cb3df4540f4b006de7f805bc0b07f8ddab3df45405828887082805bc026f26e76b5df4540
  bbox:
  - -110.0080644
  - 43.747281
  - -110.0071814
  - 43.7477253
publishable: false
gers_ids:
- 229f01e4-ba9f-4700-89c5-cabf1ebe2af4
- c2fd9737-c36c-4342-9cb6-6a1e204fac13
- 361da839-f341-4cbd-af61-e8e28337882b
- a5521f9c-4f21-4ecf-8b04-2a35439ccbeb
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: pending independent judge; complex-partial 4-of-11 contributing; ancillary
    unidentified, merged outline, anchor unverified
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004333 - Brooks Lake Lodge

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, judged HELD 2.5), `stage-5.gltf` (judge fix; no stage-4); `candidate.gltf` byte-identical to stage 5 (hash-verified, sha256 `31c24be41de2928f564fcbafae3fb82f597b650bc978bcab4751b833a3fe4a1f`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, az -112, north-porch viewpoint cf. 1981 Photo 6) and visually compared. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **HELD (stage 3), stage-5 PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first to shared Wyoming NPS cache 2026-12-30; Section 7 (incl. continuation sheets with full building inventory) read, photos viewed as contact sheets (1981 Clayton Fraser: complex NW, laundry/gas station + tack barn/storage, east facade, main/east-wing junction, north facade, Cabin 11, interiors). 1922 Western Craftsman complex, 22.5 acres, main lodge north-centre with 16 ancillary structures south; 11 contributing buildings. Lodge massed as immense Roman cross: main section 97'0"x34'0" (single tall story appearing as two), transverse end wings 23'8"x53'0" both sides near front, rear wing 20'0"x34'0"; dressed-log walls in panels, saddle-notch corners; moderate gables on notched log Howe trusses bearing on massive exterior log columns; shuttered 6/6 double-hung windows singly in wings, paired in main; vertical-log doors with strap hinges; immense open log porch centred on north facade; granite-rubble fireplaces. Inventory: gas station 17x20 ft + canopy, laundry/storage 13x20, storage 19x38, Cabins 1 (30x37), 2 (29x34), 6 (13x28+13x13), 7 (13x29), 8 (13x28), 11 (29x33), 12 (23x27), bunkhouse 21x31+10x10, stable 13x34 shed, tack barn 18x38 (1956, contributing), storage shed 21x40 (1964, contributing); caretaker's cabin (1978) and guest house (1977) non-contributing. Ancillary: one story, horizontal log, gabled, sparse ornament.

## Match decision / footprintProblem evidence

Main candidate 229f01e4 accepted as root: named 'Brooks Lake Lodge & Spa', polygon-overlap 1.00; in local frame (-22.2 deg) a cross: transverse bar u-40.8..30.0, shaft u-10.7..2.9 v-25.4..16.1. It is oversize vs documented cross (bar 70.8 m vs ~42.7 m documented), evidently merged with later additions/decks, so the lodge is modelled at documented proportions rooted on the shaft/bar, ends not filled. footprintProblem: **one-of-several** — partial complex: only 3 further defensible footprints in the match set, all SE of the lodge, modelled as **unidentified** ancillary log buildings A/B/C (not assigned to named inventory buildings): c2fd9737 long rectangle 7.5x15.9 m, 361da839 rotated rectangle 11.8x8.7 m, a5521f9c irregular ~10x10 m (identities not assigned to named inventory buildings — positions suggest east-side service/bunkhouse group rather than west guest cabins). Remaining contributing buildings (most guest cabins, gas station, stable, etc.) have no defensible footprint here and are unmodelled; far-SE small footprint 8171cba3 excluded. All modelled footprints embedded in `FOOTPRINTS` in sculpt.py. Anchor = main ring vertex-mean, unverified.

## Stages

1 Massing: Roman-cross lodge (main, rear wing, end wings), north porch deck/gable, three ancillary buildings on their footprints. 2 Openings/features: paired main windows, single wing windows, porch/exterior log columns, doors, stone chimneys, ancillary windows/doors. 3 Materials: shutters, porch truss tie/chords/king post, log-end corner stacks, eave trim (judged HELD 2.5).
5 Fix (PENDING-REJUDGE): cross corrected to documented proportions — main section 29.6 m long (97 ft, was 25.0) x 10.4 m, end wings 7.2 m deep (23'8", was 15.0) x 16.2 m (53 ft) each side at the front (v 1.8..9.0), rear wing 6.1 m deep (20 ft, was 8.0); north porch rebuilt immense and OPEN (18 m wide x 7.5 m deep, eave 6.2 m, ridge 10.2 m, roof planes only with no enclosing gable wall, massive r=0.34 log columns, legible Howe truss — tie, top chords, king post, verticals, diagonals — plus centre steps, cf. Photo 6); stone texture replaced with horizontal log coursing (`clapboard` line texture); ancillary C pyramid replaced with an evidenced gable roof (all contributing ancillary buildings are gabled in the inventory); ancillary A/B/C explicitly labelled unidentified, complex kept **4-of-11 partial**, `one-of-several` kept, merged main-outline ends unfilled, lodge not stretched to the 70.8 m bar; invented ancillary chimney removed; doors plain vertical-log leaves (no invented transoms); exterior truss columns thickened. Render viewed: open truss porch dominates the north facade between low end wings as in Photo 6; Roman-cross shaft/bar proportions now read.

## Palette / heights

Dark weathered log walls (horizontal log-course texture), grey-brown shingle roofs, dark sash, pale shutters/trim, pale granite chimney stacks. Main eave 5.2 m, ridge 8.6 m, porch eave 6.2/ridge 10.2 m, wings eave 3.3/ridge 5.4 m — photo-estimated against documented plan.

## Gaps

Partial complex (**4 of 11** contributing buildings; ancillary A/B/C unidentified, A oversize vs any single inventory service building); main footprint merged ends unmodelled, anchor unverified; remaining guest cabins/gas station/stable etc. have no defensible footprint in the match set and are absent; strap hinges simplified. No Mapillary needed (NPS sufficient for modelled buildings).

## Regression / detail check (stage 5 vs stage 3)
No documented form removed; massing corrected toward documented dimensions, porch enlarged to Photo 6 evidence, invented pyramid/chimney/transoms removed. Shuttered windows remain regular (single in wings, paired in main), not over-complicated. Silhouette: immense open truss porch and Roman cross restored; no invented silhouette remains. Largest discrepancy remains 4-of-11 partial complex + merged outline/anchor, honestly flagged.

## Judge reviews

# Judge review — 82004333 Brooks Lake Lodge (stage 3)

Independent critical judge: a separate agent who did not sculpt this model
(not the sculptor, not a same-agent second pass), 2026-12-30. Judged against
the cached nomination Section 7 text (including continuation-sheet building
inventory) and photos in the shared Wyoming NPS cache, plus README.md,
sculpt.py, render.png, and rounds/. No NPS fetch was needed (cache-first
evidence was present); no Overpass used. Judge touched only this JUDGE.md.

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
22202fe3b142822e41e53c9b175d866c12e7dae11c15572fdd6f8f9aae026da2 for both).

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule noted: HELD means below the bar and needing another fix round, not
withheld. A complex-partial model (4 of 11 contributing buildings) on an
oversize merged main footprint with an unverified anchor is not passed on
appearance alone.

## Scores (0-5)

| Massing | Openings | Features | Materials | Footprint | Mean |
|---:|---:|---:|---:|---:|---:|
| 2.5 | 3.0 | 2.5 | 2.5 | 2.0 | 2.50 |

**Verdict: HELD** — mean 2.50 < 3.5, massing/features/materials < 3,
footprint 2.0 < 3.

## Evidence summary

Section 7 + continuation sheets (read in cache): 1922 Western Craftsman
complex on 22.5 acres, main lodge north-centre with sixteen ancillary
structures to the south; 11 contributing buildings. Lodge massed as an
immense Roman cross: main section 97'0" x 34'0" (29.6 x 10.4 m, a single
tall story appearing as two), transverse end wings 23'8" x 53'0" on both
sides near the front, rear wing 20'0" x 34'0" (6.1 x 10.4 m). Dressed-log
walls laid in panels with saddle-notch corners; moderate gables on notched
log Howe trusses bearing on massive exterior log columns; shuttered 6/6
double-hung windows singly in the end wings, paired in the main section;
vertical-log doors with strap hinges; immense open log porch centred on
the north facade; granite-rubble fireplaces. Inventory with dimensions:
gas station 17x20 ft + canopy, laundry/storage 13x20, storage 19x38,
Cabins 1 (30x37), 2 (29x34), 6 (13x28 + 13x13 rear), 7 (13x29), 8 (13x28),
11 (29x33), 12 (23x27), bunkhouse 21x31 + 10x10, stable 13x34 shed,
tack barn 18x38 (1956, contributing), storage shed 21x40 (1964,
contributing); caretaker's cabin (1978) and guest house (1977)
non-contributing. Ancillary buildings: one story, horizontal log, gabled,
sparse ornament.

Photos (1981, Clayton Fraser; contact sheet viewed): Photo 6, looking
south at the north facade — low long wings flanking an immense open log
porch whose gable/truss dominates the facade. Photo 3 east facade,
Photo 4 main/east-wing junction with stone chimney and shuttered windows,
Photo 5 west along the north facade, Photo 2 laundry/gas station with
tack barn/storage beyond, Photo 7 Cabin 11, Photos 1/8/9/10 complex and
interiors.

Model/render: north-facade render shows the cross lodge (main section,
rear wing, two end wings), a centred north porch gable, shuttered single
wing windows, and three ancillary log buildings on their own footprints
SE of the lodge. The pale wall wash in render.png is a render artefact:
the glTF/sculpt wall factor is dark weathered log brown (0.34, 0.26, 0.19),
scored as such. The texture applied to those walls is "stone", not log.

## Identity flag

CONFIRMED main lodge, PROVISIONAL ancillary identities, PARTIAL complex.
The main footprint is named 'Brooks Lake Lodge & Spa' with polygon-overlap
1.00 — the lodge identity is strong. The three modelled ancillary
footprints are not assigned to named inventory buildings (positions suggest
the east-side service/bunkhouse group, not the west guest cabins), so
their identities are provisional. Only 4 of 11 contributing buildings are
modelled; most guest cabins, the gas station, stable and others have no
defensible footprint in the match set and are absent. This is a
complex-partial model and cannot pass as the listing.

footprintProblem: `one-of-several`

That is the single allowed value recorded for this building. Evidence:
the main footprint alone is 1,279.3 m2, a cross whose transverse bar spans
~70.8 m against a documented cross ~42.7 m wide — oversize/merged with
later additions/decks — so the lodge is modelled at documented proportions
rooted on the footprint shaft/bar with the merged ends unfilled, plus three
further ancillary footprints of the several the complex requires. Anchor
is the main ring vertex-mean, `verified: false`. Footprint fit is
therefore well below 3 on both completeness and main-outline grounds.

## Largest discrepancy

Partial complex on a merged main outline: 7 of 11 contributing buildings
are missing, the 3 modelled ancillary buildings are unidentified, and the
main lodge sits inside a 1,279.3 m2 outline whose bar is ~70.8 m wide
against ~42.7 m documented, on an unverified anchor. No render quality
can cure that: the model is a fragment of the listed complex, placed by
estimate inside an outline that does not match the documented building.

## Other discrepancies

- North porch is materially understated: modelled 12 x 6.5 m, eave 5.4 m,
  ridge 8.8 m, thin columns (r=0.22 m), and it renders as a small enclosed
  pale gable. Section 7 calls it immense and Photo 6 shows an open log
  truss porch dominating the north facade. The stage-3 tie beam/chords/
  king post are present in code but do not read as that truss.
- End wings are too deep: modelled v=-9..6 (15.0 m deep) against the
  documented 23'8" (7.2 m) wing dimension, so the cross reads as a long
  bar with a shallow central bump rather than a Roman cross; the main
  section is also short (25.0 m modelled vs 97 ft = 29.6 m documented)
  and the rear wing is 8.0 m deep vs 20 ft = 6.1 m documented.
- Ancillary C (irregular ~10x10 m footprint) is given an invented pyramid
  roof; every contributing ancillary in the inventory is gabled (the
  A-frame/gambrel buildings are the non-contributing 1970s pair). A
  pyramid silhouette has no evidence basis.
- Materials: log walls carry a "stone" texture; dressed-log panels,
  saddle-notch corners and log gables do not read. Shutters are pale trim
  slabs; vertical-log doors/strap hinges and Howe-truss exterior columns
  are token geometry.
- Openings are the strongest category (single shuttered wing windows,
  paired main windows in code) but main-section pairs are hidden in the
  render and window proportions are generic.
- Ancillary A (7.1 x 15.5 m) is larger than any single inventory service
  building it might represent (storage 5.8x11.6 m, tack barn 5.5x11.6 m,
  storage shed 6.4x12.2 m), compounding the unidentified-ancillary problem.

## Fixes for next round (in order)

1. Complete or honestly bound the complex: find defensible footprints for
   the remaining contributing buildings (guest cabins west, gas station,
   stable, etc.) or record the model explicitly as 4-of-11 partial with
   each modelled ancillary assigned to a named inventory building or
   labelled unidentified. Keep footprintProblem `one-of-several`.
2. Verify the main lodge's placement within the merged outline (shaft/bar
   registration against documented 97x34 ft + wings) and the anchor; do
   not stretch the lodge to fill the 70.8 m bar.
3. Rebuild the north porch to Photo 6 scale: immense, open, massive log
   columns and a legible Howe-truss gable dominating the facade.
4. Correct the cross proportions: end wings to 23'8" depth, main section
   to 97 ft length, rear wing to 20x34 ft.
5. Replace ancillary C's pyramid with an evidenced gable (or remove/
   re-identify it); replace the stone texture with horizontal log
   coursing; make saddle-notch/log-end and shutter detail read.

## Regression / detail check

Stage 1 (Roman-cross massing + porch + 3 ancillary) -> stage 2 (paired/
single windows, porch and exterior columns, doors, stone chimneys) ->
stage 3 (shutters, porch truss tie/chords/king post, log-end corner
stacks, eave trim) compared via sculpt.py build stages, rounds/ file
growth and render.png; candidate = stage 3 (hash-verified above). No
documented form was removed between stages, but detail was added in the
wrong places: stage-3 truss members and log-end stacks are present yet
illegible at render scale, while the signature silhouette elements — the
immense porch truss and the Roman-cross proportions — remain understated
or distorted, and ancillary C's pyramid roof is an invented silhouette.
Regular shuttered windows were not over-complicated. Held on
partial-complex incompleteness, footprint fit, massing proportions and
materials/features below the bar.

## Re-judge (stage 5)

Independent re-judge, 2026-12-30: separate agent who did not sculpt or fix
this model. Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`31c24be41de2928f564fcbafae3fb82f597b650bc978bcab4751b833a3fe4a1f` for both,
`cmp` clean). Judged from README evidence, sculpt.py, render.png and the
stage-3 review above; judge touched only this JUDGE.md.

Identity: CONFIRMED main lodge (named footprint, overlap 1.00),
complex-PARTIAL — 4 of 11 contributing buildings; ancillary A/B/C are
explicitly unidentified (not assigned to named inventory buildings) and
7 contributing buildings are absent. Not passed on appearance.

footprintProblem: `one-of-several` — the single allowed value. Main
outline 1,279.3 m2 with a ~70.8 m transverse bar vs ~42.7 m documented
cross (merged ends correctly left unfilled, lodge not stretched), plus
only 3 of the several ancillary footprints the complex requires; anchor
`verified: false`.

| Massing | Openings | Features | Materials | Footprint | Mean |
|---:|---:|---:|---:|---:|---:|
| 3.5 | 3.0 | 3.5 | 3.0 | 2.0 | 3.00 |

**Verdict: HELD** — pass bar is mean >= 3.5, no category < 3, footprint
>= 3; mean 3.00 < 3.5 and footprint 2.0 < 3 (ship-everything: held for
another round, not withheld).

Per-fix regression/detail check (stage 5 vs stage 3): cross corrected to
documented proportions (main 29.6 m / 97 ft, end wings 7.2 m / 23'8"
deep x 16.2 m, rear wing 6.1 m / 20 ft) — Roman cross now reads instead
of a long bar, no documented form removed; north porch rebuilt immense
and open (18 x 7.5 m, ridge 10.2 m, roof planes only, r=0.34 columns,
legible Howe truss with tie/chords/king post/verticals/diagonals, centre
steps) and dominates the north facade in the render as in Photo 6 —
signature silhouette restored, truss no longer token geometry; stone
texture replaced with horizontal log coursing; ancillary C pyramid
replaced with an evidenced gable — invented silhouette gone; invented
ancillary chimney and door transoms removed, doors plain vertical-log
leaves; exterior truss columns thickened. Shuttered windows remain
regular (single in wings, paired in main), not over-complicated;
shutters are still pale slabs and saddle-notch/log-end stacks crude,
strap hinges simplified. Ancillary A remains oversize vs any single
inventory service building it might represent.

## Largest remaining discrepancy

Partial complex on a merged main outline: 7 of 11 contributing
buildings missing (most guest cabins, gas station, stable, etc.),
modelled ancillary A/B/C unidentified, and the lodge placed by estimate
inside a 1,279.3 m2 outline whose bar is ~28 m wider than documented,
on an unverified anchor. The improved lodge render does not make this
the listed complex.

Next: (1) find defensible footprints for the remaining contributing
buildings and assign A/B/C to named inventory buildings or keep them
labelled unidentified — 4-of-11 cannot pass; (2) verify lodge
registration within the merged outline (shaft/bar against documented
97 x 34 ft + wings) and verify the anchor, without stretching to the
70.8 m bar; (3) make saddle-notch corners, shutters and strap hinges
read beyond slabs/blocks.
