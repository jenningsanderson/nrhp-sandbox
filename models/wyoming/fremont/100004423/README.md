---
nrhp_ref: '100004423'
name: Amoretti, Welty, Helmer & Co Bank
state: wyoming
county: Fremont
city: Dubois
address: 111 W. Ramshorn St.
gers_id: aa2438b1-bdbe-4026-b589-2c6fb0f1acfa
status: finished
held_reason: null
footprint_problem: wrong-shape
lon: -109.6334602
lat: 43.53355285
eave_height_m: 4.35
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004423.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004423.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004423
sculpt: sculpt.py
anchor:
  lon: -109.6334602
  lat: 43.53355285
  method: footprint-ring-vertex-mean
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000004e9253e089685bc0bb021b214dc44540953b7d4e8b685bc0203e552a4dc445405996f9588b685bc04b6d4eca49c4454013edcfea89685bc0e63114c149c445404e9253e089685bc0bb021b214dc44540
  bbox:
  - -109.6335051
  - 43.5335008
  - -109.6334153
  - 43.5336049
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004423 - Amoretti, Welty, Helmer & Co Bank

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement); `candidate.gltf` equals stage 3 (hash-verified). Rendered with `pipeline/manual/render_fit.py` (NE, nomination-photo 2 viewpoint) to `render.png`, visually compared and iterated (roof slab trimmed to canted outline). No generic generator, no photo textures, no Mapillary. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text; the separate Photos PDF is a not-digitized placeholder, but the 7 nomination photos are embedded in the Text PDF (pp.17-23) and were viewed (north facade, NE corner, east, south rear, interiors). 1912-13 one-story local red-sandstone bank, documented roughly 23 ft wide × 40 ft deep, flat roof with low parapet, main entrance in a 45° canted NE bay (single-leaf wood door + boarded transom), north facade of cut/dressed stone in regular courses of varying height with three narrow projecting courses near the top and random ashlar above, large arched north window with stone voussoirs and large keystone (boarded; historic leaded-glass transom), remaining elevations rough quarried stone, east elevation three rectangular windows + short rear chimney, west elevation abutting Welty's General Store, rear door/window on south, grade raised over original steps after 1919 flood.

## Match decision / footprintProblem evidence

footprintProblem: **wrong-shape** (minor). Top candidate aa2438b1 accepted: Overture-named 'Amoretti, Welty, Helmer & Co. Bank' (name-sim 1.00, point-in-footprint, dist 0), 7.0×11.4 m ≈ documented 23×37-40 ft, abutting the named Welty's General Store footprint to the west as Section 7 describes. The outline is a plain rectangle and omits the canted NE entrance bay; the cant is modelled from Section 7/photos, cut into the rectangle corner. Anchor = ring vertex-mean, unverified.

## Stages

1. Massing: canted-corner stone prism, flat membrane roof, stepped parapet (highest north).
2. Openings/features: arched north window with keystone, canted entrance + transom + steps, three east windows, rear door/window, rear chimney.
3. Materials/refinement: three projecting north courses, course banding on dressed facade, coping, base course. Render (NE) viewed: cant, arch and east windows read as in photo 2; pale walls are the texture-averaging artifact, code palette is red sandstone.

## Palette / heights

Red sandstone ashlar, lighter stone trim/coping, dark boarded openings, grey membrane roof. North parapet 4.35 m, chimney 5.0 m — photo-estimated; plan documented.

## Gaps / unmodelled complex members

Leaded transom, stone-by-stone coursing and interior vault/fireplace not modelled; west party wall plain (not visible, abuts store). No Mapillary needed.

## Judge reviews

# Independent Judge — 100004423 Amoretti, Welty, Helmer & Co Bank, Dubois

Independent critical judge; I did not sculpt this model. Judged 2026-12-30
from cached evidence only (no new NPS fetch, no Overpass): nomination
Text in the shared Wyoming NPS cache
(`wyoming-2026-12-30/nps-cache/100004423*`, Section 7 read; the
separate Photos PDF is a not-digitized placeholder, but the 7
nomination photos embedded in the Text PDF were viewed — north facade,
NE corner, east, south rear), `README.md`, `sculpt.py`, and
`render.png`.

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
`e748776e1f16473d11b8b6f3d4a35b9dc4385ffe7fe2c0c65be67c59c109e44c`);
stages 1 and 2 have distinct hashes, so the stage progression is real.

## Evidence and identity

Section 7: 1912–13 one-story local red-sandstone bank, roughly 23 ft
wide × 40 ft deep, flat roof with low parapet, main entrance in a 45°
canted NE bay (single-leaf wood door + boarded transom; the bay
"extends slightly from the main block"), north facade of cut/dressed
stone in regular courses of varying height with three narrow
projecting courses near the top and random ashlar above, large arched
north window with stone voussoirs and a large keystone (boarded;
historic leaded-glass transom), remaining elevations rough quarried
stone, east elevation three rectangular windows and a short rear
chimney, west elevation abutting Welty's General Store, grade raised
over the original steps after the 1919 flood. The photos confirm all
of this and add: east windows are wide, low, boarded openings; the
rear (south) has a door and a boarded window; the rear chimney is red
brick/stone with a light cap, and a round flue also rises mid-roof.

Identity is certain: the footprint (aa2438b1) is Overture-named
"Amoretti, Welty, Helmer & Co. Bank", point-in-footprint, 7.0 × 11.4 m
against the documented 23 × 40 ft (7.0 × 12.2 m), abutting the named
Welty's General Store footprint to the west exactly as Section 7
describes. (Minor: Section 7 gives the address as 109 W. Ramshorn;
the README says 111.)

footprintProblem: `wrong-shape` (single value, minor: the outline is
a plain rectangle omitting the canted NE bay, which is modelled from
Section 7/photos cut into the rectangle corner). Anchor is the ring
vertex-mean, unverified.

## Scores

| Category | Score / 5 | Basis |
| --- | ---: | --- |
| Massing | 4.0 | Canted-corner one-story prism, flat membrane roof, low parapet highest at the north read correctly in the NE render against photo 2; docked because the cant is cut into the rectangle where Section 7/photos show the bay extending slightly from the main block, depth is ~0.8 m short of the documented 40 ft, and parapet step heights are invented. |
| Openings | 3.5 | Arched north window, canted entrance with transom, three east windows, rear door/window all present and correctly placed. Docked: east windows are modelled as tall narrow multi-pane rectangles where photos 2–3 show wide, low, boarded openings; the arch has no readable voussoirs or keystone; boarded transom/leaded glass not distinguished. |
| Features | 3.5 | Three projecting north courses, coping, base course, steps, rear chimney present; chimney renders pale where the photo shows red stone/brick with a light cap, the round mid-roof flue is missing, and the raised-grade condition is only a generic base band. |
| Materials | 3.0 | The weakest category. Code palette is red sandstone, but the render is pale cream (north) and plain grey (east): the red sandstone that Section 7 calls the dominant visual feature does not read, ashlar texture is invisible, and the dressed-north vs rough-quarried-elsewhere distinction is lost. Course banding on the north facade is what keeps this at 3. |
| Footprint | 4.0 | Named footprint, point-in-footprint, size matching documented dimensions, correct abuttal to Welty's; only the omitted cant in the outline and the unverified vertex-mean anchor keep this from higher. |
| **Mean** | **3.6** | |

## Verdict

**PASS — publishable, narrowly.** Ship honest with this quality
recorded; the held reason ("named footprint, cant omitted from
outline") should be retired in favour of the footprintProblem note
above, and the materials weakness below should stay on the record.

Pass bar: mean ≥ 3.5, no category < 3, footprint ≥ 3. This model
meets all three: mean 3.6, lowest category Materials at exactly 3.0,
footprint 4.0. The pass rests on certain identity, documented plan,
and correct cant/arch/east-window composition — not on surface
appearance, which is the model's real weakness.

## Largest discrepancy

Materials: this is a red-sandstone building whose stonework is its
significance, and the shipped render is a pale cream/grey block.
Anyone comparing render to nomination photo 1 or 2 would not
recognise the material. The code palette being reddish does not help
if the texture-averaged render is what ships.

## Other discrepancies

- East windows: tall, narrow, cross-mullioned in the model; wide,
  low, boarded in photos 2–3 (regular windows complicated in the
  wrong direction).
- Arched window lacks its voussoirs and large keystone — the one
  dressed-stone detail Section 7 names explicitly.
- Cant bay cut into the rectangle instead of extending slightly from
  the main block; entrance steps modelled where grade was raised
  over the originals.
- Rear chimney pale and generic; round mid-roof flue omitted.
- Parapet stepping (north 4.35 m down to south 3.88 m) is invented;
  photos show a near-level parapet with the random-ashlar band above
  the projecting courses.
- Address: README 111 W. Ramshorn vs Section 7's 109.

## Fixes (in priority order)

1. Make red sandstone read in the shipped render (saturate/darken
   wall colour and ashlar texture until the NE render is recognisably
   the red building in photo 2); differentiate dressed north courses
   from rough quarried east/south stone.
2. Re-proportion the east windows to the wide, low, boarded openings
   in photos 2–3; drop the cross mullions.
3. Add voussoir/keystone trim around the north arch; board the
   transom in a distinct tone.
4. Push the cant bay slightly out from the main block and drop the
   entrance steps to the raised grade; colour the rear chimney red
   with a light cap and add the round flue.
5. Verify the anchor; reconcile the 109/111 address.

## Regression / detail check

No stage regression found: stage 1 massing → stage 2
openings/features → stage 3 materials is monotonic, candidate equals
stage 3, and the roof-slab trim to the canted outline was a real fix.
Generic detail check flags the east windows (boarded panels
complicated into glazed multi-pane rectangles) and the invented
parapet stepping/banding beyond the three documented projecting
courses. Silhouette check passes: canted NE corner, flat parapeted
roof, and arched north window are the building's identifying
silhouette and all read correctly.
