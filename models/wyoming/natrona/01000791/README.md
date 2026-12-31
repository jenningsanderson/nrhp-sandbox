---
nrhp_ref: 01000791
name: Ohio Oil Company Building
state: wyoming
county: Natrona
city: Casper
address: 159 N. Wolcott St.
gers_id: 923b7501-fd0f-4cec-85e5-8cd853023342
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate is Overture-named 'Ohio Oil Company Building' (name-sim
  1.00, point-in-footprint), U-shaped outline 43.3x55.0 m bbox against documented
  141x178 ft (43.0x54.3 m), west facade on Wolcott / north side on E. A St. as described
lon: -106.3233379
lat: 42.8510703
eave_height_m: 14.8
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000791.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000791.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000791
sculpt: sculpt.py
anchor:
  lon: -106.3233379
  lat: 42.8510703
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000b000000e97c1dddad945ac0e253a5d2f46c454006dbe3e0ad945ac063b0879bf86c454067994528b6945ac05778978bf86c4540bb809719b6945ac01203136ee86c4540e60bb501b3945ac02440f273e86c4540daeacd03b3945ac029f7f186ea6c45404e452a8cad945ac0b8b1d991ea6c454036035c90ad945ac0a9392f04ef6c45403f6b2343b3945ac01b7f47f9ee6c454087489748b3945ac05399bdc7f46c4540e97c1dddad945ac0e253a5d2f46c4540
  bbox:
  - -106.323618
  - 42.8508432
  - -106.3230925
  - 42.8513369
publishable: true
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.5
  - 4.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000791 - Ohio Oil Company Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, NW view) and visually compared with the nomination NW-corner photo. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 continuation read, photos viewed (NW corner: north side on E. A Street left, west facade on Wolcott Street right, both granite entrances visible). Four-story light tan brick Art Deco commercial building, flat roof, general U-shaped configuration open to the east with a recessed light court/parking between the north wing (1948-49) and south wing (1955-56, anticipated in the original design), documented overall 178 ft N-S x 141 ft E-W, Flemish-bond face brick on a reinforced concrete frame, poured concrete foundation, built-up tar-and-gravel roof deck, rectangular flat-roofed penthouses for elevator and air shafts. West facade ten major sections, north side eight, delineated by uninterrupted brick pilasters from the wide granite/limestone skirting (about 4 ft) to the capped parapet; each section a recessed pair of five-light steel casement windows per floor separated by a narrower minor pilaster from the second story up; continuous Indiana limestone second-story sill with dentil-like projections, plain geometric limestone block below it, limestone accent panels between second and third stories; major/minor pilasters limestone-capped with no straight parapet line. Two west entrances three sections in from each corner, Diamond Pink Granite (charcoal) trim from sidewalk to second-story sills, projecting granite dentil band, slightly recessed twin-leaf glass doors with transom; "The Ohio Oil Company" incised over the north entrance. South/east plain brick: south facade component 50x20.5 ft with five windows per story in 2-1-2 grouping on floors 2-4 and no first-story south openings; east wing 88.5x47.75 ft with regular casement rows, recessed rear entrance, fourth-floor door to a vanished fire escape; court faces regular vertically aligned casement rows interrupted by a protruding boiler vent shaft.

## Match decision / footprintProblem evidence

Top candidate 923b7501-fd0f-4cec-85e5-8cd853023342 v2 accepted: Overture-named "Ohio Oil Company Building" (name-sim 1.00, point-in-footprint, score 115), U-shaped outline with 43.3x55.0 m bbox against the documented 141x178 ft (43.0x54.3 m), west spine on Wolcott, north wing on E. A Street, east court recess and SW facade protrusion all as described. Lower candidates to the south/east are neighbouring buildings. footprintProblem: `none` (single value). Anchor is the footprint ring vertex-mean, unverified. Overture height 11.18 m reads low for four stories and was not used for the parapet.

## Stages

1 Massing: U-plan footprint prism to parapet, flat roof slabs over spine and both wings, two roof penthouses. 2 Openings/features: west ten sections of paired casements with flanking windows at the two entrance sections, granite-trimmed twin-leaf entrances with transoms, north eight sections of paired casements, south 2-1-2 window grouping floors 2-4, east-end/court/wing-face casement rows, rear recessed entrance and fourth-floor fire-escape door, protruding court vent shaft. 3 Materials: west/north major pilasters with limestone caps, minor pilasters, limestone accent panels and geometric blocks, limestone skirting and continuous dentil second-story sill with dentil ticks, charcoal granite entrance surrounds and projecting bands, parapet coping. Render (NW) viewed: pilaster rhythm, paired windows, two dark granite entrances and flat parapeted massing read against the nomination photo; penthouses sit on the spine roof.

## Palette / heights

Light tan Flemish-bond brick, pale Indiana limestone trim/panels, charcoal granite entrances, dark steel sash, grey built-up roof. Heights photo-estimated: parapet 15.6 m (pilaster caps 15.85 m), penthouses to 17.0 m; Overture height 11.18 m noted as low.

## Gaps / unmodelled complex members

Incised "THE OHIO OIL COMPANY" lettering and the north entrance's decorative light-block bands not modelled; five-light casement subdivision approximated by mullioned rectangles; restroom four-light/three-light window variants and the filled fourth-floor court bay regularised into the standard row; flagpole in the photo not modelled; interior (movable metal partitions, travertine lobby) out of scope. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# Judge — 01000791 Ohio Oil Company Building (stage 3)

Independent judge, not the sculptor. Evidence: cached NPS nomination
Text/Photos (Section 7 + photo sheet: NW corner, west facade head-on,
south/east plain elevations, east court), README, sculpt.py, and render.png
(NW view). No Overpass used.

Identity: CORRECT — Overture-named "Ohio Oil Company Building"
(GERS 923b7501-fd0f-4cec-85e5-8cd853023342, name-sim 1.00,
point-in-footprint), west facade on Wolcott, north side on E. A St. Anchor
is the footprint ring vertex-mean, unverified.

footprintProblem: none

Verified candidate.gltf is byte-identical to rounds/stage-3.gltf
(sha256 1668ff4d2b3c1826a3d4e4411aa3b474febb5289eb0b1660a9fc48b22936b408).

| Category | Score /5 |
|---|---:|
| Massing | 4.5 |
| Openings | 4.5 |
| Features | 4.0 |
| Materials | 3.5 |
| Footprint | 4.5 |
| **Mean** | **4.2** |

Verdict: PASS

Pass-bar assessment: mean 4.2 >= 3.5, no category < 3, footprint 4.5 >= 3 —
pass bar met. Ship honest with the caveats below.

## Largest discrepancy

Material contrast is washed out: the light tan Flemish-bond brick, pale
Indiana limestone pilaster caps/panels/sill and skirting all read as one
pale cream in the render, so the Art Deco pilaster rhythm survives
geometrically but the brick-vs-limestone layering that defines the west
and north facades in the photos is largely lost. The charcoal granite
entrances are the only strong tonal accent, and they read near-black
rather than Diamond Pink Granite.

Other discrepancies: incised "THE OHIO OIL COMPANY" lettering and the north
entrance light-block bands absent; five-light steel casements approximated
by mullioned rectangles, with restroom window variants and the filled
fourth-floor court bay regularised; flagpole in the NW photo not modelled;
roof penthouses are plain wall-tone boxes and sit slightly generic against
the documented elevator/air-shaft penthouses; dentil ticks on the
second-story sill are present but barely legible at render scale.

## Fixes

1. Separate brick and limestone tones (warmer/darker tan brick against
   paler limestone) so pilasters, caps, accent panels, geometric blocks
   and the continuous second-story sill read as a second material.
2. Warm the granite entrance surrounds from near-black toward charcoal-pink
   and add the incised lettering band over the north entrance as ticks.
3. Differentiate the two roof penthouses (size/height per photo) and add
   the flagpole at the NW roof position if a further round is run.

Regression/detail check: stage 3 adds pilasters/caps, limestone panels,
skirting, dentil sill, granite surrounds and parapet coping over the
stage-2 openings — no silhouette regression; the U-plan open to the east,
ten west / eight north sections of paired casements, two entrances three
sections in from each corner, plain south 2-1-2 grouping and regular court
rows all match the nomination. Bay rhythm is regular without invented
complexity; no dormers, spires or unevidenced silhouette detail. Footprint
bbox 43.3 x 55.0 m against documented 141 x 178 ft (43.0 x 54.3 m) is an
excellent fit.
