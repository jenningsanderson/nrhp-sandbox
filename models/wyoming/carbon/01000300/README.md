---
nrhp_ref: '01000300'
name: Willis House
state: wyoming
county: Carbon
city: Encampment
address: 621 Winchell Ave.
gers_id: c54787a7-ecc3-4ed1-b4ea-fe4833f07091
status: finished
held_reason: null
footprint_problem: one-of-several
footprint_evidence: 'named candidate c54787a7 ''Willis House'' 109.5 m NE of NRHP
  point (204.0 m2, 17.1x11.9 m, OSM+Microsoft ML) accepted over unnamed c2a1e199 at
  13.5 m (11.2x9.4 m, too narrow for documented ~36x50 ft plan): width/depth track
  documented plan plus porch, and Mapillary 2017 street imagery (toebee, CC BY-SA
  4.0) shows the concrete-block clipped-gable house with SW bay at the named footprint;
  NRHP point is offset SW. Log barn (2nd contributing) has no candidate footprint
  and is unmodelled'
lon: -106.7945391
lat: 41.2081802
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000300.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000300.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000300
  mapillary: street imagery by toebee, CC BY-SA 4.0, via graph.mapillary.com (identity
    check only, no photo texture)
sculpt: sculpt.py
anchor:
  lon: -106.7945391
  lat: 41.2081802
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000005000000dffb1bb4d7b25ac07b270b04a69a44405523aaa6dab25ac068f86063a89a444078f6f0c0dbb25ac0d544fa48a59a444002cf62ced8b25ac0e873a4e9a29a4440dffb1bb4d7b25ac07b270b04a69a4440
  bbox:
  - -106.7946627
  - 41.2080967
  - -106.7944155
  - 41.2082638
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000300 - Willis House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `candidate.gltf` equals `rounds/stage-5.gltf`, cmp-verified; judged `rounds/stage-1..3.gltf` retained untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, NW front view) and visually compared with the nomination photos. No generic generator, no photo textures. Index/county README/JUDGE not touched. Status: **STAGE-5 FIX PENDING RE-JUDGE** (stage-3 judge HELD, mean 3.40, footprintProblem `one-of-several`), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched sequentially with pauses to the shared Wyoming NPS cache 2026-12-30 (200, no 429); Section 7 read, photos viewed (NW front + NE side, NW front, house+barn, SE rear, SW side + SE rear from 6th St, log barn; all 8-11-00, Richard Collier). Two-storey modified American Foursquare (1908), only two-storey masonry residence in Encampment, formed concrete block in alternating ashlar/brick-like rows with concrete quoins, molded frieze (egg-and-dart over acanthus), beveled water table over a 2-3 ft concrete-block foundation with full basement (boarded hopper windows). Asphalt-shingle roof: large clipped gables NW front and SE rear, projecting clipped gable NE side, gable-on-hip over a three-sided two-storey bay on the SW side, flared wide eaves with wainscoted soffit. NW primary entrance: seven concrete steps to a hipped-roof open porch on three molded concrete posts on a molded balustrade; bay under the porch with one large single-light window flanked by smaller double-hung windows (repeated smaller on the SW bay, both storeys); three-paneled single-light door. Other windows single/paired double-hung or single-light with molded concrete lintels and lug sills. SE rear entry formerly a small open porch, enclosed c.1930s in pressed tin, door with transom; c.1930s pressed-tin wash shed added NE side. Second contributing building: pre-house log barn NE near the alley, 21.5 x 46 ft, five rooms/former stable, full hay loft, square/round log notches, dirt floor, north access — **not modelled** (no candidate footprint in the match set).

## Match decision / footprintProblem evidence

Scrutinized as tasked. Unnamed `c2a1e199` is only 13.5 m from the NRHP point but is 11.2 x 9.4 m (106.2 m2) — too narrow/small for the documented ~36 x 50 ft two-storey plan and not identifiable as the stone house. Named `c54787a7-ecc3-4ed1-b4ea-fe4833f07091` v2 "Willis House" (OSM + Microsoft ML Buildings, 204.0 m2, ML height 4.70 m) sits 109.5 m NE of the point, but its 17.1 x 11.9 m plan tracks the documented width (~36 ft = 11.0 m) and depth (50 ft = 15.2 m plus the NW porch), its NW-SE/NE-SW orientation matches the photo captions (front NW, rear SE, bay SW), and 2017 Mapillary street imagery (creator toebee, CC BY-SA 4.0; identity check only) shows the brown concrete-block clipped-gable house with SW bay at that footprint on the NE side of the street. Identity confidence: **high**; the NRHP point is simply offset SW (toward 6th St). footprintProblem: `one-of-several` — house modelled, log barn unmodelled for lack of a footprint. Anchor is the footprint ring vertex-mean, unverified.

## Stages

5 (judge fix): true clipped (jerkinhead) gables front NW and rear SE — vertical gable fields with shoulders at u=±2.6 m/h=8.16 m, clip planes to ridge ends, barge trim, flared eave tier — keeping the NE projecting clipped gable (trapezoid field + clip plane) and gable-on-hip over the SW bay, now faceted to three sides with windows on centre and angled facets; porch roof rebuilt as a readable hip (eave 3.5 m, top 4.85 m, shorter ridge) on the three posts; quoins softened flush (0.21–0.30 m half-width); pressed-tin rear-porch enclosure and NE wash shed distinguished in dark tin material with vertical ribs; front second-storey centre window made small/wide per front photo. Log barn still unmodelled (no defensible footprint, not invented). FOOTPRINTS/anchor unchanged.

1 Massing: main block inside the outline (porch takes the NW strip), SW two-storey bay, hip-capped clipped-gable main roof (ridge NW-SE), NE projecting gable, porch deck + hip roof, NE wash-shed lean-to. 2 Openings/features: porch bay window + flankers, entry door, three front second-storey windows, three porch posts with balustrade rails and steps, SW bay windows both storeys, NE/SW side windows, SE rear door and windows, basement hoppers, chimney. 3 Materials: water-table and frieze bands, foundation band, alternating corner quoins, porch entablature and brackets. Render (NW, matching the front photos) viewed: porch, balustrade, quoins, clipped roof and concrete-block tone read against the photos; ashlar texture carries the wall colour.

## Palette / heights

Grey-brown molded concrete block (ashlar texture carries the colour), dark grey-brown asphalt shingles, pale concrete trim, dark glazing. Eave 6.4 m, ridge 9.6 m estimated from photos/plan (ML footprint height 4.70 m is eave-biased and not used).

## Gaps / unmodelled complex members

Log barn (contributing) unmodelled — no footprint candidate; do not invent one. Stage-5: bay faceted, clipped gables modelled as jerkinheads, pressed tin distinguished by material/ribs (texture still abstracted); egg-and-dart frieze abstracted as a band. Mapillary used only to verify identity (attribution above).

## Judge reviews

# Independent stage-3 judge — 01000300 Willis House

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`cd7856f48457b96d3d3dedbb9c06f6055ca8ac76269c100a2e9f7ec455923197`).

## Evidence viewed

- Nomination Section 7 in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/01000300.txt`
  (Text/Photos PDFs alongside): two-storey modified American Foursquare,
  ~36 x 50 ft, formed concrete block in alternating ashlar/brick-like rows,
  concrete quoins, beveled water table over a 2–3 ft foundation with boarded
  basement hoppers, asphalt-shingle roof with large clipped gables front/rear,
  projecting clipped gable on the NE side, gable-on-hip over a three-sided
  two-storey SW bay, flared wide eaves, molded egg-and-dart frieze; NW entrance
  up seven steps to a hipped-roof open porch on three molded posts on a molded
  balustrade, bay under the porch with a large single-light window flanked by
  double-hung windows (repeated on the SW bay both storeys); c.1930s pressed-tin
  rear-porch enclosure and NE wash shed; second contributing log barn
  (21.5 x 46 ft) NE near the alley.
- Nomination photos `01000300-sheet.jpg` (NW front + NE side, NW front,
  house+barn, SE rear, SW side + SE rear, log barn; 8-11-00): the clipped
  front gable dominates the NW elevation, porch posts/balustrade and block
  coursing read clearly.
- `README.md`, `sculpt.py` (main block 11.0 x 14.2 m + porch strip inside the
  11.9 x 17.1 m outline, boxed SW bay, hip-capped main roof eave 6.4 m /
  ridge 9.6 m, NE cross gable, wash-shed lean-to, quoins/frieze/water-table
  bands) and `render.png` (NW front) viewed against the photos.

## Identity / footprint

Identity accepted, high confidence despite the offset: named candidate
`c54787a7-ecc3-4ed1-b4ea-fe4833f07091` "Willis House", 109.5 m NE of the NRHP
point, 204.0 m2, 17.1 x 11.9 m — width tracks the documented ~36 ft plan and
depth the 50 ft plan plus porch, orientation matches the photo captions, and
2017 Mapillary street imagery (toebee, CC BY-SA 4.0) shows the concrete-block
clipped-gable house with SW bay at that footprint. The nearer unnamed
candidate is too narrow for the documented plan. The contributing log barn
has no candidate footprint and is unmodelled.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.4** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Roof form: the hip-capped main roof reads in the render as one large plain
hip plane, so the signature large clipped gable that dominates the NW front
in every nomination photo is effectively absent — the front second storey
sits under a hip slope instead of in a clipped-gable field with flared eaves.
The porch roof likewise reads as a flat shed slab rather than a hipped roof,
and the SW three-sided bay is boxed.

## Fixes, in order

1. Rebuild the main roof with true clipped gables front (NW) and rear (SE) —
   steep gable fields with clipped tops and flared eaves — keeping the NE
   projecting clipped gable and the gable-on-hip over the SW bay; facet the
   SW bay to three sides.
2. Give the porch a readable hipped roof on its three posts, and soften the
   oversized protruding quoin blocks toward the flush molded quoins in the
   photos.
3. Distinguish the pressed-tin rear-porch infill and NE wash shed in material
   from the concrete block; model the log barn only if a defensible footprint
   is found — do not invent one.

---

# Independent re-judge stage 5 — 01000300 Willis House

Re-judge did not sculpt this model. `candidate.gltf` verified byte-identical
to `rounds/stage-5.gltf` (cmp clean; sha256
`f6198bfb0d8f10d3fea296640b370a5b0a64fc81da4486e25573b53b272df895` for both;
stage-3 hash differs), so the stage-5 candidate is what was judged. No NPS
fetch and no Overpass use by this re-judge; cached evidence only.

## Evidence viewed

- Nomination Section 7 and photos in the shared Wyoming NPS cache
  (`01000300.txt`, `01000300-sheet.jpg`): two-storey modified American
  Foursquare, ~36 x 50 ft, formed concrete block with quoins, water table,
  molded frieze, large clipped gables NW front / SE rear, projecting
  clipped gable NE, gable-on-hip over a three-sided two-storey SW bay,
  flared eaves, hipped-roof NW porch on three molded posts over a
  balustrade, pressed-tin rear-porch enclosure and NE wash shed, and the
  second contributing log barn (21.5 x 46 ft) NE near the alley.
- Stage-5 `README.md`, `sculpt.py` `build5()` and `render.png` (NW front)
  against those photos: true clipped (jerkinhead) gable fields front/rear
  with barge trim and flared eave tier, NE projecting clipped gable,
  faceted three-sided SW bay with windows on centre and angled facets,
  readable hipped porch roof on the three posts, quoins softened flush,
  pressed-tin enclosure/wash shed distinguished in dark ribbed material,
  front centre second-storey window small and wide per the front photo.

## Identity / footprint

Identity accepted, high confidence, unchanged from stage 3: named candidate
`c54787a7-ecc3-4ed1-b4ea-fe4833f07091` "Willis House", 109.5 m NE of the
NRHP point, 204.0 m2, 17.1 x 11.9 m, tracking the documented ~36 x 50 ft
plan plus porch, with 2017 Mapillary street imagery (toebee, CC BY-SA 4.0)
showing the concrete-block clipped-gable house with SW bay at that
footprint; the nearer unnamed candidate is too narrow for the documented
plan. The contributing log barn still has no candidate footprint and is
unmodelled — not invented.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.50** |

Verdict: **PASS** (bar: mean >= 3.5, no category < 3, footprint >= 3 — met
exactly; under ship-everything it ships either way, honestly labelled
one-of-several with the log barn unmodelled). Improved from stage-3 mean
3.40, where the absent clipped front gable held massing back.

## Largest discrepancy

The clipped gable now reads, but its field is blank above the frieze band
while the second-storey windows sit below that band, so the front still
reads slightly less integrated than the photo, where the windows sit in
the gable field; concrete-block coursing remains illegible at render
scale (walls read smooth tan) and the pressed-tin wash shed reads
near-black. The unmodelled contributing log barn remains the largest
completeness gap.

## Regression check

Stage 3 -> 5: accessor bbox grew only marginally (about 21.22 x 18.90 ->
21.28 x 19.04 m) from the faceted bay/flared eaves, height unchanged
(10.15 m, chimney); regular windows stay regular, the centre front window
was intentionally shrunk to photo scale, quoins went from protruding to
flush, porch roof from slab to hip, no feature lost. No regression found;
the silhouette-detail fix (clipped gable, not hip plane) is real.
