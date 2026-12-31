---
nrhp_ref: '16000264'
name: Dayton Mercantile
state: wyoming
county: Sheridan
city: Dayton
address: 408 Main St.
gers_id: c94ef355-0fb3-4f1b-b0a7-ef3e02da769f
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; outline depth merges body/rear deck/awning; false front/roof
  legibility below bar
lon: -107.26300221666668
lat: 44.87561305
eave_height_m: 6.9
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000264
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; outline depth merges body/rear deck/awning; false front/roof
    legibility below bar
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.26300221666668
  lat: 44.87561305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000b86004e8d2d05ac018963fdf16704640d3f4d901d7d05ac08f0e59ee167046400fb16609d7d05ac0bb8509fe12704640a5034823d5d05ac07fc97cf6127046403ac31e24d5d05ac014d10a6712704640533cd3f0d2d05ac04455a75e12704640b86004e8d2d05ac018963fdf16704640
  bbox:
  - -107.2631248
  - 44.8755606
  - -107.2628727
  - 44.8756998
publishable: false
---

# 16000264 - Dayton Mercantile

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix
round); candidate hash equals stage 5.
Rendered with `pipeline/render_gltf_png.py` (`render.png`, fixed isometric
view) and compared with the nomination photos. No generic generator, no
photo textures. Index/county README are the coordinator's; not touched
here. Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**. Nomination PDFs cache-first from NPS
pdfhost (fetched sequentially 2026-12-30, no 429); Mapillary not needed.

## Evidence (Section 7 read; embedded 2015 photos viewed)

- Photos PDF not digitized separately; Text PDF embeds 2015 exteriors.
- 1882 store enlarged 1901 (Croghan's Hall ballroom above), two-storey
  wood frame, 50 x 53 ft, ~2,640 sq ft/floor, false front east to Main St,
  large storefront windows, two single entries plus double-door/transom
  entry at the south end to the upstairs stair, paneled band between
  floors, three 9-over-9 upper windows, pent-roof band, carved
  "Croghan's Hall" nameplate, scrolled-bracket cornice band, centre
  triangular pediment with vent + dentils, hipped asphalt roof (text also
  says gable hidden by facade; photos show hip), white siding/green trim,
  north wall mostly blank vertical siding with paired window at west end,
  rear second-storey deck (1996) wrapping south over a shed addition,
  south enclosed stair, rear sliding windows/door.

## Match decision / footprintProblem evidence

Named candidate `c94ef355` "Dayton Mercantile", 2.3 m from NRHP point,
284.5 m2, 20.2 x 15.5 m. NS width matches the 50 ft facade; EW depth is
53 ft body + ~2 m rear deck + ~2 m storefront awning, i.e. the outline
merges body/deck/awning (footprintProblem: merged appurtenance depth).
Modelled in those three zones inside the outline; anchor is the ring
vertex-mean, identity confirmed by name/address/dimensions.

## Stages

1. Massing: body, hip roof, false front + pediment, awning, rear deck/
   shed/stair volumes.
2. Openings/features: storefront doors/windows, upper windows, pediment
   vent, north/south/west openings.
3. Materials/refinement: floor/pent/nameplate bands, cornice brackets,
   deck rails/posts, chimney. Candidate = stage 3.

## Palette / heights

White clapboard, dark-green trim/awning/deck, green-grey shingle roof.
Eave 6.9 m, hip ridge 8.6 m, false front 9.0 m, pediment 10.0 m.

## Gaps

- Carved nameplate lettering simplified to ticks; dentils/scroll brackets
  simplified to bracket blocks.
- Deck stair form simplified; interior ballroom/stage not modelled.

## Judge reviews

# 16000264 Dayton Mercantile — Stage 3 Judge Review

Independent judge note: I am not the sculptor. This is an independent critical
judge pass on the stage-3 candidate only; no geometry was changed.
`candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf`
(md5 22a92a1d4611550a22fabbf344947351 for both).

## Evidence summary

Cached nomination Section 7 and embedded 2015 photos in the Text PDF were
read/viewed (Photos PDF not digitized separately): 1882 store enlarged 1901
with Croghan's Hall ballroom above, two-storey wood frame, 50 x 53 ft, about
2,640 sq ft/floor, east false front to Main St, large storefront windows, two
single entries plus a double-door/transom entry at the south end to the
upstairs stair, paneled band between floors, three 9-over-9 upper windows,
pent-roof band, carved "Croghan's Hall" nameplate, scrolled-bracket cornice
band, centre triangular pediment with vent and dentils, hipped asphalt roof
(text also says gable hidden by the facade; photos show a low hip), white
siding with green trim, north wall mostly blank vertical siding with a paired
window at the west end, 1996 rear second-storey deck wrapping south over a
shed addition, south enclosed stair, rear sliding windows/door. README,
render.png and sculpt.py were checked; triangular shards on wall/window
planes are triangulation/render artifacts — sculpt.py places regular openings.

Identity flag: correct
FootprintProblem recommendation: wrong-shape

The named candidate 2.3 m from the NRHP point matches name, address and the
50 ft facade width, so identity is correct. The 20.2 x 15.5 m outline is not
the 50 x 53 ft body rectangle: its depth merges body, rear deck and
storefront awning. Modelling those three zones inside it mitigates the
problem and earns footprint credit, but the outline shape itself remains
wrong for the historic body and the zone split is inferred, not surveyed.

## Scores

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 3.0 |
| Mean | 3.10 |

Verdict: HELD

Pass-bar assessment: fails on mean. Mean 3.10 is below 3.5, although no
category is below 3 and Footprint 3.0 meets footprint >= 3. Ship everything
with this quality noted; do not withhold the model.

## Largest discrepancy

The false front — the building's defining face — does not read as photographed.
Solid dark-green bands for the paneled floor band, nameplate and cornice
swallow the facade, the centre pediment and its vent are barely legible, and
the hip roof plane runs flush to the false-front plane so the roof reads as a
single huge dark slab spilling over the front instead of a low hip set behind
a tall white parapet facade with green trim (2015 east-facade photo).

## Other discrepancies

- "Croghan's Hall" nameplate is a blank dark band; in the photos it is a
  light panel with carved lettering under a thin pent roof. Scrolled brackets
  and dentils are generic blocks; projecting signboards in the photos are
  absent.
- Storefront rhythm is approximate: picture windows and the two single
  entries plus south double door/transom are present in code, but the awning
  on thin posts obscures them in the render and their proportions are wider/
  lower than the photographed storefront.
- Rear deck is a slab with rails on thin posts; the photographed deck is a
  substantial timber structure with stair, wrapping south over the shed
  addition. The south enclosed stair volume and its roof read as an
  unexplained block.
- North blank wall is correct in principle but panel triangulation makes it
  look subdivided; the paired west-end window is present.
- Chimney is an invented-looking accent block with no clear nomination/photo
  basis at that size/position; verify or remove.
- White/green palette is right, but the roof/awning green is too dark and
  uniform against the photographed green metal/shingle tones.

## Fixes

1. Rebuild the east facade hierarchy from the 2015 photo: white false front,
   thin green pent-roof band, light nameplate panel (lettering as geometry or
   a clearly labelled simplification), bracketed cornice, and a legible centre
   pediment with vent; pull the hip roof back behind the false-front plane.
2. Re-proportion the storefront: two single entries flanked by tall picture
   windows, south double door with multi-light transom, awning depth/posts
   matched to the photo so openings remain visible.
3. Give the rear deck real timber posts, stair and south wrap over the shed
   addition; clarify the south enclosed-stair roofline against the text.
4. Verify the chimney in photos/text or remove it; add the projecting
   signboards or record them as a known gap.
5. Record footprintProblem `wrong-shape` (body/deck/awning merged depth) in
   the index even though the zones are modelled, and re-judge independently.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer); no geometry changed.
Verified `candidate.gltf` byte-identical to `rounds/stage-5.gltf`
(md5 6786021dc70972713e7fe885a45f75b4). Checked README/JUDGE/render.png/
sculpt.py against cached nomination text and embedded 2015 photos.

Identity flag: correct
footprintProblem: wrong-shape

Identity remains correct (named candidate 2.3 m from the NRHP point, 50 ft
facade width), but the 20.2 x 15.5 m outline still merges the 50 x 53 ft
body with rear deck and storefront awning depth. Modelling the three zones
inside it earns footprint credit; the outline shape and inferred zone split
are unchanged, so footprintProblem stays wrong-shape.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 3.0 |
| Mean | 3.00 |

Verdict: HELD

Pass-bar assessment: fails on mean. Mean 3.00 < 3.5, although no category is
below 3 and Footprint 3.0 meets footprint >= 3. Ship with quality noted.

## Largest remaining discrepancy

The east false front still does not read as photographed, and the hip roof
still dominates as one huge dark-green slab: although the hip is now set
0.5 m behind the false-front plane in code, in the render it spills to the
facade and overwhelms the white parapet, pediment and nameplate hierarchy
seen in the 2015 east-facade photo. The defining face remains cluttered
bands and ticks rather than a tall white false front with green trim.

Improved/regressed vs stage 3 (mean 3.10 -> 3.00): mixed; facade hierarchy
improved but materials/roof regressed in legibility, net slightly worse.
Per-fix: (1) white false front, thin pent band, light nameplate panel with
letter ticks, bracketed cornice, pediment with vent, hip pulled back —
partly done, all present in code but barely legible in render and the green
pediment trim field is an unevidenced-looking triangle; (2) storefront
re-proportioned (south double door + transom, two single entries, picture
windows, 9-over-9 sash bars) — done in code, still obscured by the awning
and its thin posts; (3) rear deck posts r=0.16, joist band, south-wrap stair
— done, stair/deck still read as solid green blocks, not timber; (4) chimney
shrunk to a small trim stack and a projecting signboard added — done, sign
is a blank slab; (5) footprintProblem wrong-shape recorded — retained here.

Regression/detail check: openings remain regular (three upper windows,
storefront rhythm, blank north wall with paired west window); no irregular
overlapping openings. Detail pass: nameplate lettering, scrolled brackets,
dentils and signboards are token blocks/ticks; roof/awning/deck green is
too dark and uniform versus the photographed tones, which is why Materials
drops from 3.5 despite the correct white/green palette.

Next fixes if HELD: (1) pull the hip further behind and lower its visual
weight, lighten roof/awning green, and make the false-front hierarchy
(white field, pent band, nameplate, cornice, pediment/vent) legible at
render scale; (2) open the storefront by matching awning depth/posts to the
photo; (3) timber-tone deck/stair with open risers/rails; then re-judge.
