---
nrhp_ref: '98001041'
name: Ramshorn Dude Ranch Lodge
state: wyoming
county: Teton
city: Moose
address: SE corner of park, 2.5 mi. NW of Kelly, Wy
gers_id: b9abef8d-55c8-420e-a64d-eb6a0fe553cc
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-building
footprint_evidence: supplied top candidate f8e936d0 (0.7 m, 65.0 m2) is a small cabin
  south of the lodge and 3ace3ea7 Dining Lodge west is the moved Hunter-Hereford dining
  residence, not this lodge; reassigned to named Main Lodge b9abef8d v2 in local Overture
  extract (height 6.11 m, about 57 m N of NRHP point, stepped 12.4 m south/central
  + 10.2 m north-offset-west outline, 30.0 m N-S, exactly the three-component plan)
lon: -110.5970511
lat: 43.6703024
eave_height_m: 4.3
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001041
sculpt: sculpt.py
anchor:
  lon: -110.5970511
  lat: 43.6703024
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (local extract overture-wy-00039.json, named Main
    Lodge)
  version: 2
  wkb: 0103000000010000000a0000005b5eb9de36a65bc01d966137c7d5454050018b5734a65bc0a0185932c7d54540d383825234a65bc0f0a2af20cdd54540084f8d3c35a65bc01a225d22cdd545404a10093a35a65bc0302aa913d0d5454084679d4c37a65bc019e8da17d0d54540e486df4d37a65bc03d0cad4eced545400d068d4f37a65bc0206f0388ccd54540a8401cda36a65bc08baf2c87ccd545405b5eb9de36a65bc01d966137c7d54540
  bbox:
  - -110.5971259
  - 43.6701415
  - -110.5969435
  - 43.670413
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 98001041 - Ramshorn Dude Ranch Lodge

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate = `rounds/stage-5.gltf`, sha256-verified (rounds/stage-1..3 retained)). Rendered SW/west-front with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Stage-3 judge mean 3.00 (massing 3.0, openings 3.0, features 2.0, materials 3.0, footprint 4.0), FAIL below pass bar; stage-5 fix applied per JUDGE.md largest fixes, not yet re-judged. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 + continuation read; photos viewed)

Text+Photos fetched cache-first sequentially (paced, no 429) to the shared Wyoming NPS cache 2026-12-31; Section 7 and continuation pp.1-3 read, photos viewed (north component/stone fireplace view SE, west front, south gable with solar collector, interiors). Ca.1935 log lodge on a concrete-wall foundation, irregular footprint of two 1.5-story side-gabled components (central slightly higher than south) plus a 1-story side-gabled north library/lounge offset west, its west roof slope continuing the central slope. Saddle-notched logs, cement daubing with lath stops, flush log ends, wood-shingle gable roofs, enclosed eaves, large exterior cut/coursed limestone fireplace in the north wall, exterior stone chimney in the central south wall mostly hidden by the south component, shed-roof eyebrow dormer in the west slope of the south component, recessed west front porch on log columns offset north in the central component with entries to central and north components, rear east entry under an open gable on pole columns. Historic hopper/casement/sliding-sash windows with 5-in white butt-joint trim; south gable half-story paired casements, emergency ladder and fiberglass solar collector; protruding joist ends divide the south half-story. Only the lodge is nominated; the surrounding Teton Science School campus (including the moved Hunter-Hereford dining residence) is not modelled.

## Match decision / footprintProblem evidence

**The supplied match is the wrong building.** `wyoming-matches.json` records[98001041] top candidate `f8e936d0-639a-49a5-81de-bd3bc6c5079a` (65.0 m2, dist 0.7 m) is a small cabin south of the lodge, far too small for the three-component lodge, and candidate `3ace3ea7` named "Dining Lodge" to the west is the moved Hunter-Hereford residence converted to a dining room, explicitly a different building in Section 7. Searching the local Overture extract `overture-wy-00039.json` (2026-12-16.0) found the named **"Main Lodge"** footprint `b9abef8d-55c8-420e-a64d-eb6a0fe553cc` v2 (OpenStreetMap + Microsoft ML Buildings, height 6.11 m) about 57 m north of the NRHP point: a stepped outline with a 12.4 m-wide south/central block and a 10.2 m-wide north block offset west, 30.0 m N-S overall — exactly the documented three-component plan. That footprint was used. footprintProblem: `wrong-building`, recording the supplied-match failure; the reassigned footprint's identity is firm by name and plan. Anchor is the footprint ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: south and central 1.5-story side-gabled components (central higher), 1-story north component offset west, tapered limestone north fireplace/chimney, central south stone chimney, stovepipe/vents. 2 Openings/features: west-front sliding/casement/hopper rhythm, recessed porch with deck/log columns/two entries, eyebrow dormer, east-rear windows and open-gable porch on pole columns, central north exposure, south gable windows/casements/ladder/solar collector. 3 Materials: concrete foundation band, log-course shadow lines, flush corner stacks, enclosed-eave fascia bands, protruding south joist ends. Render viewed: three-component stepped massing, north fireplace, eyebrow dormer and south gable read against the photos.

5 Fix (judge largest: black-box solar collector, dark-slot porch/box dormer, merged components/pale chimney caps): two flat pale fiberglass solar panels 0.09 m proud tight to the east half of the south wall with ladder in front, recessed porch opened with pale deck, three fat log columns, porch roof and both entries as solid plank doors with trim frames, eyebrow dormer flattened to a low wide front/window band merging into the west slope, component separation via differing overhangs, ridge caps, dark fascia and junction strips, north limestone fireplace and central south chimney rebuilt as tapered coursed stone mass down the wall. Named Main Lodge footprint/anchor unchanged. Fresh `render.png` viewed.

## Palette / heights

Brown saddle-notched logs (clapboard texture carries log coursing), brown-grey wood-shingle roofs, pale limestone fireplace, dark openings with light trim. Heights: Overture Main Lodge height 6.11 m; modelled central ridge 6.45 m, south 6.05 m, north 5.35 m, limestone chimney cap 6.38 m, eaves 3.25-4.3 m photo-estimated.

## Gaps / unmodelled complex members

Campus cabins/residences, ice house, barn and the Hunter-Hereford dining residence are not modelled (only the lodge is nominated). Triangular-cut trim members and sash light patterns abstracted; solar collector modelled as a plain panel. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# 98001041 — Ramshorn Dude Ranch Lodge — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`/`README.md`, building
`README.md`, nomination Section 7 + continuation pp.1–3 and photos in the
Wyoming NPS cache, and compared `render.png` against them.
footprintProblem: `wrong-building` (supplied top candidate is a small cabin
south of the lodge; reassigned to the named "Main Lodge" footprint).

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`ed89dc979bf71e2b7a34f737bbf8c1be1d8d92eb9f81d2cf32a9a8cb17c6163f`, both).

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.0 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.00** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Largest fixes

1. **Solar collector is a huge black box (largest).** Photo (south gable, view
   NNW): two flat, pale fiberglass panels leaning flat against the east half
   of the south wall beneath the half-story casements. Render shows a deep
   dark block jutting ~1 m out from the wall at mid-height, reading as an
   attached shed. Flatten it to thin panels tight to the wall, pale them, and
   keep the emergency ladder beside the east casement.
2. **Recessed porch reads as a dark slot; dormer as a box.** Documented: recessed
   west-front porch offset north in the central component on log columns with
   decking and two entries; small shed-roof eyebrow dormer centered in the
   south component's west slope. Render shows a narrow black notch with no
   legible columns/deck/entries, and a boxy protruding dormer. Open the porch
   recess with visible log columns and both doors; flatten the dormer into the
   roof slope as an eyebrow.
3. **Three components merge; chimneys are pale caps.** Central (slightly
   higher) and south 1.5-story components plus the 1-story north component
   offset west are present, but the roofs form one near-continuous brown slab
   with weak height/offset breaks, and both stone chimneys (large cut/coursed
   limestone north fireplace; central south chimney) read as small pale caps
   above the ridge. Sharpen the component steps and give the chimneys stone
   mass/coursing down the wall, not just caps.
4. Keep: reassignment to the named Main Lodge stepped footprint (30 m N–S,
   north block offset west) is convincing and correctly rejects the supplied
   cabin and the Hunter-Hereford dining residence; white-trimmed window rhythm
   and south-gable ladder/casements are right. Footprint fit 4.0 despite
   `wrong-building`, because the reassigned identity is firm by name and plan.

---

## Independent re-judge after stage 5

Independent critical judge (did not sculpt). Read `SKILL.md`, building
`README.md`, prior `JUDGE.md`, nomination text in the Wyoming NPS cache
(Section 7 + continuation), and compared `render.png` against them.
footprintProblem: `wrong-building` (supplied candidate rejected; reassigned
to the named "Main Lodge" footprint).

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`abf10135e20264a32f578c82bf8bc991878292eb0a136bd0858266ab32268ab0`, both).

### Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.20** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 6+).**

### Largest fixes

1. **Recessed porch still a dark slot; eyebrow dormer now a slit (largest).**
   Documented character-defining recessed west porch on log columns with
   decking and two entries still reads as a narrow notch with columns
   barely separable and neither entry legible; the south-component eyebrow
   dormer has flattened past recognition into a thin slit in the west
   slope. Widen/lighten the porch recess so deck, fat log columns and both
   plank entries read, and give the dormer a low but visible curved/shed
   eyebrow front with its window band.
2. **Components still merge; chimneys still pale caps.** Central and south
   1.5-story components form one continuous brown roof slab with a weak
   height step (north 1-story offset reads better), and both stone
   chimneys — large cut/coursed limestone north fireplace, central south
   chimney — still show only as small pale caps above the ridge in this
   view, with no coursed stone mass. Sharpen the central/south step and
   junction, and carry tapered coursed stone down the visible wall faces.
3. Keep: solar collector fixed — flat pale panels tight to the south wall
   with ladder, no longer a black box; white-trimmed window rhythm;
   reassignment to the named Main Lodge stepped footprint (footprint fit
   4.0 despite `wrong-building`). Regression check: solar/porch/dormer
   changes are directionally right, but porch and dormer legibility did
   not actually improve in the render — do not add further detail until
   those read.
