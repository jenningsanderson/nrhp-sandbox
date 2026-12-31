---
nrhp_ref: '87000787'
name: US Post Office--Powell Main
state: wyoming
county: Park
city: Powell
address: 270 N. Bent St.
gers_id: b388464c-8792-4a7e-bd0a-427e7f73f997
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: wyoming-matches.json top candidate named 'United States Post Office',
  score 53.4, dist 0.3 m, area 580.9 m2, height 5.42 m; T-plan outline = 1937 original
  block east + narrower 1973 rear addition west, exactly as documented in Section
  7
lon: -108.7580344
lat: 44.7552233
eave_height_m: 5.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000787.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000787.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000787
sculpt: sculpt.py
anchor:
  lon: -108.7580344
  lat: 44.7552233
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000009000000362d67a57f305bc01bd1e231a8604640548b2da97f305bc060234910ae604640f2a1fabd83305bc04ee6690aae6046405de223bd83305bc0014f5ab8ac6046409173ac9c87305bc084d151b3ac6046409d94939a87305bc0505436aca960464010bba58b83305bc0cdd13eb1a9604640b19b638a83305bc09e53da2ca8604640362d67a57f305bc01bd1e231a8604640
  bbox:
  - -108.7582771
  - 44.7551323
  - -108.7577909
  - 44.755312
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

# 87000787 - US Post Office--Powell Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, cmp-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (1984: view to SW, east front '270', view to NW, lobby mural). 1937 one-story (raised basement) red brick Stripped Classical post office, flat built-up roof behind plain brick parapet with sandstone coping; symmetrical five-bay east front, recessed central three bays, doubled entry with 3-light transom, flanking 3-over-3 double-hung sash with plain sandstone panel below and bas-relief panel above (locomotive/ship/airplane), end bays with flat sandstone lintels/sills, sandstone water table + belt course at bay tops, six granite entry steps, iron/bronze railings, torch lanterns on buttresses flanking stairs. North and south sides identical five bays. 1973 rear (west) one-story red-brick addition, lower, flat roof, cast-stone coping: south three vehicle overhead doors + smaller overhead door to raised loading platform + pedestrian door; north two overhead doors + fixed metal sash.

## Match decision / footprintProblem evidence

Top candidate b388464c-8792-4a7e-bd0a-427e7f73f997 v2 named "United States Post Office" (OpenStreetMap + Microsoft ML Buildings), score 53.4, 0.3 m from NRHP point, at 270 N. Bent St. T-plan outline matches the documented original-plus-1973-addition plan; footprintProblem: `none` (single value). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: original block + lower rear addition, flat roofs, parapets, entry steps/buttresses. 2 Openings/features: five-bay east front with recessed centre and doubled entry, five-bay north/south sides, addition overhead/pedestrian doors and loading platform. 3 Materials: sandstone coping/water table/belt course, bas-relief and plain panels, lintels/sills, lanterns, railings. Render (SE) viewed against the 1984 SW/front photos: five-bay rhythm, recessed entry, steps, side bays and lower rear addition read correctly; brick texture carries the red wall colour.

## Palette / heights

Red brick (brick texture), dark flat roof, sandstone trim, dark sash. Heights photo-estimated: eave 5.6 m, parapet/total 5.9 m (Overture height 5.42 m).

## Gaps

Bas-relief panel motifs and '270'/lettering unlettered; lobby mural interior out of scope; addition rear (west) elevation undocumented in photos. No Mapillary needed; NPS photos sufficient.

## Judge reviews

# Judge review — 87000787 US Post Office--Powell Main

Independent judge: a separate agent who did not sculpt this model.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---:|---:|---:|---:|---:|---:|---|
| 4.0 | 3.5 | 3.5 | 3.0 | 4.0 | 3.60 | **PASS** |

- Massing/roof 4.0: one-story original block, plain parapet/flat roof and
  lower narrower 1973 rear addition read immediately as the documented
  T-plan; the small round roof chimney does not match the tall rectangular
  brick chimney in the northwest photo.
- Openings/bays 3.5: symmetrical five-bay east front with doubled entry and
  transom, five bays on each side, and the addition overhead/pedestrian
  doors are all present; the recessed central three bays barely read, sash
  divisions are generic dark panes rather than 3-over-3, and the smaller
  addition doors are squeezed/hidden at the junction in the render.
- Features 3.5: six entry steps, landing, buttresses, torch lanterns,
  railings, water table, belt course, coping and relief/plain panels are
  present, though crude and the relief motifs are blank rectangles.
- Materials/color 3.0: red-brick/sandstone/dark-roof palette is right in
  kind but the brick renders dark maroon, the trim bands are uniform pale
  stripes, and the flat roof is an undifferentiated black lid.
- Footprint fit 4.0: named footprint at 270 N. Bent St., 0.3 m from the
  NRHP point, and the two-rectangle model reproduces the original-plus-
  addition T outline and area; anchor remains unverified.

## Evidence checked

Nomination Section 7 text and the 1984 nomination photos (views to
southwest, west/front, and northwest, plus lobby mural) in the shared
Wyoming NPS cache, README.md, sculpt.py, and render.png. Candidate
verified equal to stage 3: `candidate.gltf` and `rounds/stage-3.gltf`
are identical (sha256
3c9bbde5552183d87c04360134709f4b7fcaaac3a11e88d781b354dbad94fd21).

## Identity check

FIRM. GERS `b388464c-8792-4a7e-bd0a-427e7f73f997`, named "United States
Post Office" at 270 N. Bent St., Powell, score 53.4, 0.3 m from the NRHP
point; the T-plan outline is exactly the 1937 block plus 1973 rear
addition documented in Section 7.

footprintProblem (single allowed value): `none`

## Largest remaining discrepancy

Colour and surface reading, not plan: in render.png the walls are dark
maroon with pale applied-looking trim stripes and a black roof lid,
whereas the photos show mid-red brick, a brick parapet with only a thin
sandstone coping, and sandstone confined to water table, belt course,
lintels/sills and panels. The blank pale relief rectangles and generic
dark sash further flatten the Stripped Classical front, whose identity
rests on those panels and the recessed central bays.

## Specific fixes for next round

1. Lighten/warm the brick toward the photos, thin the coping/water-table/
   belt bands, and give the parapet a brick face above the belt course;
   lighten the built-up roof slightly so it separates from the sash.
2. Deepen the central-three-bay recess and make the plain panels below
   the flanking/end windows and the three relief panels read as inset
   sandstone, not applied pale slabs; add 3-over-3 sash divisions.
3. Replace the small round chimney with the tall rectangular brick
   chimney shown in the northwest photo, at its documented position.
4. Spread the addition's smaller overhead and pedestrian doors so all
   five south openings read, with overhead-door panel divisions.
5. Narrow the entry landing/steps toward the photo proportions and make
   buttresses, lanterns and railings distinct rather than merged trim.

Judge touched only this JUDGE.md; sculpt.py and README.md were not edited.
