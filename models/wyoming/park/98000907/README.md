---
nrhp_ref: '98000907'
name: Ralston Community Clubhouse
state: wyoming
county: Park
city: Ralston
address: 969 Carbon St.
gers_id: 4b1b49c9-dfb8-4998-ae67-b93f16bbaa56
status: finished
footprint_problem: too-big
lon: -108.8680238
lat: 44.71964785
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000907.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000907.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000907
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.8680238
  lat: 44.71964785
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000bdab1e308f375bc015e0bbcd1b5c4640bece97288c375bc0da5141ea1b5c46406be745378c375bc0ea82b0091f5c464069c4cc3e8f375bc026112bed1e5c4640bdab1e308f375bc015e0bbcd1b5c4640
  bbox:
  - -108.868118
  - 44.7195985
  - -108.8679296
  - 44.7196972
publishable: true
held_reason: null
---

# 98000907 - Ralston Community Clubhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-1..3.gltf`; candidate = stage 3,
hash-verified). Rendered with `pipeline/manual/render_fit.py`
(`render.png`, SE view: east front + south side) and visually compared
with the nomination photos. Wall texture itself carries the pale shingle
colour (white baseColorFactor). No generic generator, no photo textures,
no Mapillary, no Overpass. Index/county README/JUDGE are the
coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.
Nomination Text+Photos fetched cache-first sequentially from NPS pdfhost
(200s, no 429) to the shared Wyoming NPS cache.

## Evidence (nomination Section 7 read; photos viewed)

1914 one-room schoolhouse, clubhouse since 1930. One-story hipped-roof
wood frame, enclosed vestibule on east front, gabled 1951 kitchen
addition west, concrete foundation/no basement, asbestos shingles, wood
corner boards, hip roof with central flat, asphalt shingles, brick
chimney west slope near eaves, enclosed beadboard eaves. South three
paired 1/1 + single toward front; north solid except single; west paired
partly covered by addition. Vestibule five-panel door/transom, steps/
stoop/railing, side windows, flanking singles, clipped gable (belfry
removed 1951). Kitchen south six-light door + paired, west small 2/2
pair, north solid. Outhouse excluded. Photos: east front, front+south,
south side, north+west rear, outhouse (1992).

## Match decision / footprintProblem evidence

No candidates in matches file (NRHP point ~1 km north of the building).
Extract search (`overture-wy-00039.json`) around published coordinates
44.719639,-108.86806 found `4b1b49c9-dfb8-4998-ae67-b93f16bbaa56` v4 at
3 m, 14.7x10.6 m ML rectangle, height 3.67 m. Depth inflated vs ~7.2 m
modelled main block (vestibule/kitchen merged, ML padding); masses
modelled inside it. footprintProblem: too-big (single value). Anchor ring
vertex-mean, unverified; never the NRHP point.

## Stages

1. Massing: main hip block, east vestibule + clipped cap, west kitchen
   gable, chimney.
2. Openings/features: south paired/single rhythm, north single, vestibule
   door/steps/flanking + side windows, kitchen door/windows/steps.
3. Materials/refinement: foundation bands, enclosed eave bands, corner
   boards, stoop railings.

## Palette / heights

Pale asbestos shingle, grey-brown asphalt roof, dark glazing. Main eave
3.6 m (Overture 3.67 m) ridge 5.6 m, vestibule cap 5.8 m, kitchen ridge
4.6 m — photo-estimated.

## Gaps

Central flat of hip approximated by ridge; beadboard eave detail and
outhouse not modelled.

## Judge reviews

# JUDGE — 98000907 Ralston Community Clubhouse

Independent judge (did not sculpt this model), stage 3. Very critical pass
against the nomination evidence summarised in README.md/sculpt.py
(Section 7 + 1992 photos: east front, front+south, south side,
north+west rear, outhouse), render.png (SE view: east front + south
side) and sculpt.py geometry. No sculpt.py/README edits; this JUDGE.md
is the only file touched. No Overpass used.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule applies: HELD would mean below the bar / iterate,
not withheld.
Candidate verified identical to stage 3: candidate.gltf md5
`5dab4a08c9458675f5bc57c5bdcccf78` == rounds/stage-3.gltf.

## Evidence

1914 one-room schoolhouse, clubhouse since 1930. One-story hipped-roof
wood frame, enclosed vestibule on the east front, gabled 1951 kitchen
addition west, concrete foundation/no basement, asbestos shingles, wood
corner boards, hip roof with central flat, asphalt shingles, brick
chimney on the west slope near the eaves, enclosed beadboard eaves.
South: three paired 1/1 windows + single toward the front; north solid
except a single; west paired partly covered by the addition. Vestibule:
five-panel door/transom, steps/stoop/railing, side windows, flanking
singles, clipped gable (belfry removed 1951). Kitchen: south six-light
door + paired windows, west small 2/2 pair, north solid. Outhouse
excluded.

## Identity

Supported, anchor unverified. No matches-file candidates (NRHP point
~1 km north of the building); extract search around the published
coordinates 44.719639,-108.86806 found
`4b1b49c9-dfb8-4998-ae67-b93f16bbaa56` v4 at 3 m, a 14.7x10.6 m ML
rectangle, height 3.67 m, on the building's E-W long axis with the
front east as documented. Anchor is the ring vertex-mean, unverified,
never the NRHP point.

## footprintProblem

`too-big` (single value, as declared). The ML rectangle's depth is
inflated versus the ~7.2 m modelled main block (vestibule/kitchen
merged, ML padding); masses are modelled inside it. Model bbox
16.26 x 8.41 m including steps/railings/roof overhang, so depth sits
well inside the polygon while steps and eaves project slightly beyond
its east/west ends; chimney top at 6.0 m in code exceeds the README's
5.8 m total height.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 4.0 | 4.0 | 3.5 | 3.5 | 3.0 | 3.60 | **PASS** |

- Massing/roof 4.0: main hip block, east vestibule with clipped cap and
  lower west kitchen gable read immediately in render.png with correct
  hierarchy and E-W axis; the hip's documented central flat is
  approximated by a ridge.
- Openings/bays 4.0: south three paired + single rhythm, north single,
  vestibule door/transom with flanking and side windows, and kitchen
  south door/paired + west pair all match Section 7 counts and
  placement; paired windows render as wide mullioned panels rather
  than two distinct 1/1 sashes.
- Features 3.5: brick chimney on the west slope, steps/stoop railings,
  foundation and enclosed-eave bands and corner boards are present and
  legible; beadboard eave detail is only a band, outhouse correctly
  excluded.
- Materials/color 3.5: pale shingle walls, grey-brown asphalt roof and
  dark glazing are the documented palette; walls render greyer than
  pale and the wall texture is clapboard, not asbestos shingle.
- Footprint fit 3.0: correctly inside the too-big ML rectangle in
  depth with masses subdivided as documented; docked for steps/eaves
  projecting beyond the rectangle ends and the unverified anchor.

## Largest remaining discrepancy

Roof and surface fidelity, not form: the hipped roof's central flat is
a ridge, the vestibule cap is a hip rather than a true clipped gable,
and pale asbestos shingles render as grey clapboard — so at map scale
it is unmistakably this clubhouse, but close up the documented roof
geometry and siding material are approximated. None of these drops a
category below 3, so the model passes the bar as-is.

## Fixes for next round

1. Model the hip roof's central flat as a flat, and the vestibule cap
   as a clipped gable, per Section 7/photos.
2. Lighten walls to the pale asbestos-shingle tone and use a shingle
   rather than clapboard texture; separate paired 1/1 sashes with a
   visible centre mullion/frame.
3. Reconcile chimney height (6.0 m in code) with the stated 5.8 m total
   height, and pull steps/eaves inside the footprint rectangle or
   document the projection.
4. Verify the anchor against imagery/published coordinates and record
   the check; keep it flagged unverified until then.
