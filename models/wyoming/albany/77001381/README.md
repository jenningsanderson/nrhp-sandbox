---
nrhp_ref: '77001381'
name: Boswell, N. K., Ranch
state: wyoming
county: Albany
city: Woods Landing
address: S of Woods Landing off WY 230 (headquarters SW SW Sec. 14, T21N, R77W)
gers_id: 011e975f-25c0-4b8b-8999-06b244935ef2
status: held
footprint_problem: one-of-several
lon: -106.014123
lat: 41.0020336
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001381
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; provisional identity: zero candidates, extract-found
    merged house+guest cabin envelope; 2 of 24 structures modelled'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.014123
  lat: 41.0020336
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (local extract overture-wy-00038.json, extract
    search)
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000f00000095b6b8c6e7805ac0d3e583544080444084961a46e6805ac09a7d1ea33c804440865ad3bce3805ac0751195fc3e8044405becf659e5805ac05bd7c3f2428044409c06fb65e6805ac0435376fa41804440bf21f9efe6805ac025aa5c4d43804440b448c961e6805ac001e8e6d143804440a70aa1dee7805ac0d514127a478044405f9dbef9e8805ac0dcd7817346804440ad0cf49ae8805ac0d18b248b45804440a0168387e9805ac07e795caf448044407d8857a3e8805ac08bd1297e4280444065a2adefe8805ac02035dc3642804440f4311f10e8805ac0bc4791104080444095b6b8c6e7805ac0d3e5835440804440
  bbox:
  - -106.01426696777344
  - 41.00185012817383
  - -106.01388549804688
  - 41.00218200683594
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; provisional identity: zero candidates, extract-found merged
  house+guest cabin envelope; 2 of 24 structures modelled'
---

# 77001381 - Boswell, N. K., Ranch

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 5 (stage-3 sha was 4e56b99108f4659faccb7b20fea7f09e3bf717838fb7f731f5bb76801417b62f). Rendered with `pipeline/manual/render_fit.py`
(`render.png`, SE view) and visually compared with the nomination
photos; texture carries the wall colour (no near-white texture wash).
No generic generator, no photo textures, no Mapillary. Index/county
README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**,
publishable false. Nomination Text+Photos fetched cache-first sequentially
from NPS pdfhost (200s, no 429) to the shared Wyoming NPS cache.

## Evidence (nomination Section 7 read; photos viewed)

Headquarters complex of 24 structures on the east bank of the Big Laramie River, bisected E-W by a graded road: south side a 1.5-story log ranch house (1873, hewn dovetail corners — the only dovetail example), log shed, three log cabins, two frame sheds, log corrals; north side a one-story log barn with loft (raised roof, halved-log corners), bunkhouse, workshop, seven frame sheds, two privies, corrals. Lean-to added to the south side of the ranch house; a log structure just south remodelled as a guest cabin. Photos: ranch house with full-width shed-roof porch on log posts, steep shingle gable, chimney; log barn with board gable + round vent; Calso gas pump by the road. Model is the ranch house + guest cabin only (one building of the complex).

## Match decision / footprintProblem evidence

wyoming-matches.json has **zero candidates** (huge NRHP polygon, centroid -106.0288,41.0153 is not the headquarters). Extract search of the local Overture 2026-12-16.0 parts at the published headquarters coordinates 41.0022,-106.0144 (SW SW Sec. 14 T21N R77W; ranch/county south boundary is the Wyoming-Colorado line) found the HQ cluster in overture-wy-00038.json: overlapping OSM/ML rectangles NW (barn/corrals class) and detailed outline 011e975f-25c0-4b8b-8999-06b244935ef2 v2 SE of the point (height 4.75 m, OSM+Microsoft ML), consistent with the south-side ranch house + guest cabin merged envelope (32.0x36.8 m bbox). Chosen that footprint; identity provisional (unnamed, merged envelope), footprintProblem: `one-of-several` (single value; 24-structure complex). Anchor is the footprint ring vertex-mean, unverified; never the NRHP polygon centroid.

## Stages

1 Massing: 1.5-story log ranch house on a -33-degree axis, steep shingle gable, south lean-to, smaller guest cabin NW inside the envelope, chimneys. 2 Openings/features: porch-front door/windows, rear and gable-end windows, full-width front porch (shed roof, log posts, rail, deck, steps), guest-cabin door/windows/porch. 3 Materials: horizontal log-course bands, dovetail corner log ends, stone foundation, eave band; clapboard texture carries the weathered log wall colour.

## Palette / heights

Weathered brown logs, grey-brown shingle roof, stone foundation/chimneys. Eave 3.6 m, ridge 6.2 m photo-estimated (Overture height 4.75 m between).

## Gaps

Footprint identity provisional — judge should verify ranch-house vs guest-cabin placement within the merged envelope; barn, bunkhouse, sheds, corrals, privies, bridge and gas pump not modelled; window rhythm generic-regular. No Mapillary used (remote private ranch).

## Stage 5 fix (2026-12-30, HELD 3.10) — PENDING RE-JUDGE — COMPLEX-PARTIAL

**Scope, prominent:** this record models the SOUTH-side group only (ranch
house + guest cabin + log shed + corrals). The north-side log barn with
loft/round vent, bunkhouse, workshop, sheds and privies across the graded
road are not in this footprint and are not modelled; placing them inside
this envelope would misplace them. Identity remains provisional.

Per JUDGE fixes: (1) placement verified against the outline — at
u=+32 deg (NE) the merged envelope is axis-aligned (u -7.5..9.5,
v -20.3..15.2) in two lobes joined by a neck, matching Section 7
geography (guest cabin just south of ranch house): ranch house now on
the north lobe, guest cabin + south log shed + log corrals filling the
south lobe, long axes NE, porch fronts SE/south. Stage 3's -33 deg axis
had the guest cabin NW of the ranch house with the SE lobe empty.
(2) Principal south-side structures added (log shed, corrals) and scope
explicitly complex-partial as above, instead of inventing the barn here.
(3) Dovetail corners legible: alternating protruding log-end boxes at
every ranch-house corner; lean-to rebuilt enclosed on the east end with
its own shed roof, distinct from the porch roof. (4) Window rhythm per
photo: door centre, paired windows each side, gable/rear windows.
FOOTPRINTS/anchor unchanged, one-of-several.
`candidate.gltf` == `rounds/stage-5.gltf`; stages 1-3 retained untouched.
Renders viewed (SE + SW): pair spans the envelope, dovetail ends and
corrals read. Status: **PENDING RE-JUDGE**, publishable false.

Stage-5 candidate sha256 `152ffc0c525b2c0d819acbb7215b5a7f6a6d043d18108bd8d95e156d7f5def01`.

## Judge reviews

# JUDGE — 77001381 Boswell, N. K., Ranch

Independent judge (did not sculpt), 2026-12-30, stage 3. Evidence: README
nomination Section 7 summary + photo description, render.png viewed,
candidate bounds checked. candidate.gltf == rounds/stage-3.gltf
(md5 212de67ab3592b35b15779c82a8312a4, verified). Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Ship-everything: HELD = below bar /
iterate, not withheld. Complex-partial coverage alone is not a pass.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 3.0 | 3.5 | 2.5 | 3.10 | **HELD** |

## Identity / footprintProblem

Identity PROVISIONAL: zero match candidates; chosen footprint
011e975f-25c0-4b8b-8999-06b244935ef2 is an unnamed merged envelope
(32.0x36.8 m bbox) SE of the published headquarters point, interpreted as
south-side ranch house + guest cabin. Placement of the two modelled
buildings inside that envelope is unverified. footprintProblem:
`one-of-several` confirmed (24-structure headquarters complex; model
covers ranch house + guest cabin only). Anchor = footprint ring
vertex-mean, unverified; never the NRHP polygon centroid.

## Evidence summary

Headquarters complex of 24 structures bisected E-W by a graded road:
south side 1.5-story log ranch house (1873, hewn dovetail corners — the
only dovetail example), log shed, three log cabins, two frame sheds, log
corrals, lean-to on ranch house south side, guest cabin just south; north
side log barn with loft, bunkhouse, workshop, seven frame sheds, two
privies, corrals. Photos: ranch house full-width shed-roof porch on log
posts, steep shingle gable, chimney; log barn board gable + round vent.

## Largest remaining discrepancy

Footprint fit: the modelled pair spans ~26x18 m inside a 32.0x36.8 m
merged envelope, so most of the chosen footprint is empty and neither
building's position/orientation within it is verified against the
envelope's actual outline — the model could be sitting on the wrong part
of the complex. Compounding this, only 2 of 24 structures are modelled
(barn, bunkhouse, sheds, corrals, privies absent), so as a record of the
listed complex it is a partial vignette, however well the ranch house
itself reads.

## Specific fixes (next round, in order)

1. Verify ranch-house vs guest-cabin placement/orientation against the
   footprint outline (and any aerial evidence); align model extent to
   the envelope or re-choose a tighter footprint.
2. Add at least the principal missing structures (log barn with loft +
   round vent, bunkhouse) or explicitly scope the record as
   ranch-house-only with the complex-partial flag prominent.
3. Make dovetail corner log ends and the south lean-to legible; the
   lean-to currently merges into the porch roof read.
4. Regularise window rhythm to photos (porch front, gable ends, rear).

## Re-judge (stage 5)

Independent re-judge (did not sculpt), 2026-12-31. Evidence: README
nomination Section 7 summary + photo description and stage-5 fix note,
render.png viewed (SE), candidate bounds checked (span
28.48 x 33.23 m, height 7.0 m). candidate.gltf ==
rounds/stage-5.gltf (md5 61bd6c55cc96c54c1053cca48e01bee8, verified
byte-identical). Pass bar: mean >= 3.5, no category < 3, footprint
fit >= 3. Ship-everything: verdict is quality only, HELD = below bar /
iterate, not withheld. Provisional complex-partial coverage is not
passed on appearance alone.

### Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 3.5 | 3.5 | 2.5 | 3.20 | **HELD** |

### Identity / footprintProblem

Identity PROVISIONAL, unchanged: zero match candidates; chosen
footprint 011e975f-25c0-4b8b-8999-06b244935ef2 is an unnamed merged
envelope (32.0x36.8 m bbox) SE of the published headquarters point,
interpreted as the south-side ranch house + guest cabin group.
Placement was re-derived from the outline's two lobes, but no named
source, aerial check or other independent evidence confirms this
envelope is that group or that the buildings sit correctly within it.
footprintProblem: `one-of-several` (single allowed value;
24-structure headquarters complex, model covers the south-side group
only — ranch house, guest cabin, log shed, corrals; north-side log
barn with loft/round vent, bunkhouse, workshop, sheds and privies
across the graded road are not modelled). Anchor = footprint ring
vertex-mean, unverified, never the NRHP polygon centroid.

### Evidence summary

Headquarters complex of 24 structures bisected E-W by a graded road:
south side 1.5-story log ranch house (1873, hewn dovetail corners —
the only dovetail example), log shed, three log cabins, two frame
sheds, log corrals, lean-to on ranch house south side, guest cabin
just south; north side log barn with loft, bunkhouse, workshop,
seven frame sheds, two privies, corrals. Photos: ranch house
full-width shed-roof porch on log posts, steep shingle gable,
chimney; log barn board gable + round vent.

### Largest remaining discrepancy

Footprint fit / identity, not appearance: the model now fills the
merged envelope far better, but the envelope itself remains an
unnamed, unverified interpretation, and the record still covers only
the south-side group of a 24-structure complex — the signature north
log barn and bunkhouse are absent. A better-looking vignette inside
an unconfirmed footprint does not clear the footprint-fit bar.
Secondarily, in render the broad roofs dominate, the ranch-house
porch-front rhythm is largely obscured, and the dovetail corner ends
are not legible at render scale.

### Specific fixes (next round, in order)

1. Independently verify the envelope identity/placement (aerial or
   other non-Overpass evidence) or re-choose a tighter, identifiable
   footprint; until then footprint fit stays below 3.
2. Either model the north-side principal structures on their own
   verified footprints or keep the complex-partial scope explicit
   wherever the record is published.
3. Make dovetail corner ends and porch-front window rhythm legible
   in render (scale/contrast), without enlarging roofs further.

### Regression check

No appearance regression; stage-3 fixes 1 (placement re-derived:
ranch house north lobe, guest cabin + shed + corrals south lobe,
long axes NE, span up from 26.1x18.4 m to 28.5x33.2 m against the
32.0x36.8 m envelope), 3 (dovetail ends, enclosed east lean-to) and
4 (photo window rhythm) landed as claimed, and fix 2 was taken as
explicit complex-partial scoping plus south-side additions rather
than inventing the barn inside this envelope — the honest choice.
What did not change is the provisional identity, which is why this
remains HELD despite the improved model. Footprint/anchor unchanged,
stages 1-3 retained.
