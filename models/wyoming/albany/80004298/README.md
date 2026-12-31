---
nrhp_ref: '80004298'
name: Blair, Charles E., House
state: wyoming
county: Albany
city: Laramie
address: 170 N. 5th St.
gers_id: f94f9379-120d-4fd7-89d1-9a500c2f636e
status: finished
held_reason: null
footprint_problem: none
lon: -105.5910239
lat: 41.31352455
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004298.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004298.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004298
sculpt: sculpt.py
anchor:
  lon: -105.5910239
  lat: 41.31352455
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000083c6a75bd1655ac0e8b8bf1f23a84440f2cea10cd5655ac0232d95b723a84440400d2950d5655ac05505590520a84440d0042f9fd1655ac01a91836d1fa8444083c6a75bd1655ac0e8b8bf1f23a84440
  bbox:
  - -105.5911446
  - 41.3134591
  - -105.5909032
  - 41.31359
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 80004298 - Blair, Charles E., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-1..3.gltf` retained exactly as judged and
`rounds/stage-5.gltf`; `candidate.gltf` equals stage 5,
hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`)
and visually compared with the evidence photos. No generic generator, no photo
textures. Index/county README/JUDGE are the coordinator's; not touched.
Status: **PENDING RE-JUDGE** (stage-3 mean 3.40 HELD), publishable false.

Hashes (sha256): candidate = stage-5 `9a38560c09c9f137223980544d4eb438e534d44ec918710d634c2b9f69004420`;
stage-3 `89328246a61772541d5685d3eb7013e6e58ce28e2262fb0210121118e72435b8`;
stage-1 `521725036663641a404c50204bf20705be9d2f35e4b20a3b67451282897b5426`; stage-2 `087f79cf9c33a9ffae6ca5b745b12b3fa2f0e59a86f98249d7c803e5b30b5cd6`.

## Evidence

Section 7 + Photos PDF viewed (east/front + north facades looking southwest; interior hall/stair, parlor, bedroom): 2.5-storey basically rectangular brick house (Rawlins clay) on raised stone foundation, faces east on a corner lot, cast-iron fence on north/east lot lines; projections for chimney breasts and three two-storey slanted bays; wood trim/sashes painted dark brown; 1/1 double-hung windows with unequal sashes, plain brick heads, rusticated stone lug sills; asymmetrical bell-cast gable/hipped roofs, large pedimented cross gables over the bays with small Palladian windows (wood keystones, stained-glass centre round-arch sash); broad eaves, molded fascias, molded wood modillions at the bays; three corbelled brick chimneys at the eaves flares; single-storey raised porch along the east front, shallow hipped roof on paired Ionic columns on brick pedestals (balustrade removed), shallow pediment asymmetrically on the south end of the front over the paneled door with sidelights; asphalt shingles replacing wood.

## Match decision / footprintProblem evidence

Accepted top candidate `f94f9379-120d-4fd7-89d1-9a500c2f636e` named 'Charles E. Blair House' v2, point-in-footprint, score 107.9, 238.9 m2 parallelogram 18.8x12.5 m at 170 N. 5th St. **footprintProblem: none** (single value); identity firm by exact name + point + address. Main-block/east-bay/porch split inside the parallelogram is estimated from the photo (porch strip at the east edge). Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point.

## Stages

1 Massing: main brick block with hip/gable roof assemblage, east/north/south slanted two-storey bays with pedimented cross gables, raised east porch with shallow hipped roof. 2 Openings/features: regular 1/1 sash both floors all elevations, large east-bay windows, front door with sidelights at the south end of the front, Palladian gable windows, paired Ionic porch columns on brick pedestals, stone steps. 3 Materials/refinement: raised stone foundation, dark-brown trim/fascia bands, modillion brackets at bays, three corbelled brick chimneys (tall NE chimney as photographed). Rendered NE with `pipeline/manual/render_fit.py` and viewed against photo 1 (east front + north side): cross gables, porch, bays and tall chimney read correctly. 5 Judge fix: walls and chimneys recoloured to blond/buff Rawlins brick per Section 7 (texture carries the colour; stages 1-3 retained the wrong red-brown), porch columns/modillions/trim painted dark brown, stone foundation/sills kept pale; missing paired Ionic columns on blond-brick pedestals added across the east-bay front; shallow triangular porch pediment with dark barge added over the south-end front door, with explicit sidelights; windows rebuilt as true 1/1 double-hung with unequal sashes (meeting rail above mid-height, no vertical mullion), plain brick heads and rusticated stone lug sills; gable windows made tripartite Palladians with wood keystone and pale stained centre arch; chimney caps corbelled in stepped blond-brick courses. Re-rendered NE (Photo #1 viewpoint, `render.png`) and viewed: blond-brick/dark-trim contrast, supported porch roof and pediment read correctly.

## Palette / heights

Stage 5: blond/buff Rawlins brick walls and chimneys (Section 7; the stage 1-3 red-brown was wrong), dark asphalt-shingle roof, dark-brown wood trim/columns/modillions, pale stone foundation/sills. Eave 7.0 m, main ridge 10.8 m, tall chimney 12.3 m from photo proportions; Overture ML height 5.52 m is below eave and not used.

## Gaps / unmodelled

Main-block/bay/porch split inside the parallelogram estimated; cast-iron fence, frame garage and scrolled chimney brace rods not modelled (stained centre Palladian sash indicated pale); west/south window counts regular-rhythm estimates. Pending independent re-judge.

## Judge reviews

# Judge review — 80004298 Blair, Charles E., House (stage 3)

Independent judge (did not sculpt this model), 2026-12-30. Very critical
pass against the nomination Section 7 text and Photos PDF captions/views
(NPS PDFs linked in README), README, `sculpt.py` and `render.png`
(northeast view: east front + north side, matching Photo #1). Pass bar:
mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything rule:
HELD means below the bar and needing another fix round, not withheld.
Judge touched only this JUDGE.md; `sculpt.py`/README not edited. No
Overpass used.

Candidate verification: `candidate.gltf` == `rounds/stage-3.gltf`,
byte-identical (`cmp` clean), sha256
`89328246a61772541d5685d3eb7013e6e58ce28e2262fb0210121118e72435b8`,
matching the README hashes. README completeness: front matter complete
(ref/name/city/address/GERS/status/held reason/footprint problem/
lon-lat/heights/materials links/anchor with WKB + bbox/quality pending/
publishable false) and body carries Evidence, Match decision, Stages,
Palette/heights and Gaps. Record defect: the Palette section states
"Red-brown brick", contradicting Section 7's blond brick (below), and
Gaps does not list the missing porch columns across the east bay;
anchor `verified: false` and quality `pending` are correct pre-judge
states for the coordinator to update.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 4.0 | 3.5 | 3.5 | 2.5 | 3.5 | **3.40** | **HELD** |

## Evidence / identity / footprintProblem

Evidence: 2.5-storey basically rectangular house at 170 N. 5th St.,
faces east on a corner lot, brick fired from Rawlins clay on a raised
stone foundation, projections for chimney breasts and three two-storey
slanted bays; all wood trim, columns, sashes and soffits painted dark
brown; 1/1 double-hung windows with unequal sashes, plain brick heads,
rusticated stone lug sills; asymmetrical bell-cast gable/hipped roofs,
large pedimented cross gables over the bays with small Palladian windows
(wood keystones, stained-glass centre round-arch sash); broad eaves,
molded fascias, molded wood modillions at the bays; three corbelled
brick chimneys at the eaves flares, braced by scrolled iron rods;
single-storey raised porch along the east front, shallow hipped roof on
paired Ionic columns on brick pedestals (balustrade removed), shallow
pediment asymmetrically on the south end of the front over the paneled
door with sidelights; asphalt shingles replacing wood. Section 7
significance is explicit that the house's distinction includes its
"blond brick", unavailable in Wyoming before the turn of the century.
Render shows the hip/cross-gable roof assemblage, east and north bays
with Palladian gable windows, raised porch with paired columns and
steps, regular two-storey sash rhythm, stone foundation and three
chimneys including the tall northeast stack.

Identity: FIRM. Matched footprint `f94f9379-120d-4fd7-89d1-9a500c2f636e`
named 'Charles E. Blair House', point-in-footprint, 238.9 m2
parallelogram 18.8x12.5 m at the documented address — exact name, point
and address converge. Anchor is the footprint ring vertex-mean, never
the NRHP point (verified flag still false).

footprintProblem: `none` (single value, as assigned). The
main-block/bay/porch split inside the parallelogram is estimated from
the photo, with bays and porch deck at the outline edges and roof
overhangs marginally beyond; that estimation, not any identity or
containment failure, caps footprint fit at 3.5.

## Largest remaining discrepancy

The dominant wall material is the wrong colour: the model (and README
palette) render the house in red-brown brick, where Section 7 twice
identifies the Rawlins-clay walls as blond (yellowish/buff) brick — the
very feature the nomination calls out as the house's late-Victorian
distinction. The porch columns and modillions also render pale/trim
coloured where Section 7 says columns and all wood trim are painted dark
brown. Massing and bay/porch composition are the strongest of this
tranche, but the house does not read as the blond-brick Blair House at
render distance, which is why Materials/color is 2.5 and the verdict is
HELD despite a 3.40 mean.

## Regression / detail check

Stage 3 adds the raised stone foundation, dark trim/fascia bands,
modillion brackets and three chimneys over stage 2 openings; no geometry
regression seen and windows stay regular. Remaining detail defects:
windows render with four-pane mullion grids rather than 1/1 unequal
sashes, and plain brick heads / rusticated stone lug sills are absent;
Palladian gable windows are single arches, not tripartite with keystone
and stained centre sash; the shallow porch pediment over the south-end
front door is simplified out (honestly labelled in Gaps); paired porch
columns stop either side of the east bay, leaving the porch roof
unsupported across the bay front; chimneys are plain tall blocks without
corbelling or brace rods; cast-iron fence and frame garage are documented
omissions. West/south window counts are regular-rhythm estimates.

## Specific fixes for next round

1. Recolour walls and chimneys to blond/buff Rawlins brick (and correct
   the README palette); paint porch columns, modillions and trim dark
   brown per Section 7, keeping the stone foundation/sills pale.
2. Add the missing paired Ionic columns on brick pedestals across the
   east-bay front so the porch roof is supported along the whole front,
   and add the shallow triangular porch pediment over the south-end
   front door with sidelights.
3. Make windows read as 1/1 double-hung with unequal sashes, plain brick
   heads and rusticated stone lug sills; make the gable windows true
   tripartite Palladians with keystone and stained centre sash.
4. Corbel the three chimney caps at the eaves flares (brace rods
   optional/documented) and check chimney heights against Photo #1.
5. Re-render the Photo #1 northeast viewpoint after the palette fix;
   the blond-brick/dark-trim contrast is the pass/fail read.

## Re-judge — stage 5 (independent)

Independent re-judge (did not sculpt this model), 2026-12-31. Audit first:
`candidate.gltf` == `rounds/stage-5.gltf`, sha256
`9a38560c09c9f137223980544d4eb438e534d44ec918710d634c2b9f69004420`,
matching the README hash; stage 3 retained at
`89328246a61772541d5685d3eb7013e6e58ce28e2262fb0210121118e72435b8`.
Re-read Section 7 and viewed the Photos PDF (Photo #1, east front +
north side) sequentially from NPS (paced, no Overpass), against README
and `render.png` (northeast, Photo #1 viewpoint). Pass bar: mean >=
3.5, no category < 3, footprint fit >= 3. Ship-everything rule: HELD
means below the bar and needing another fix round, not withheld; this
model clears the bar. Judge touched only this JUDGE.md append.

### Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 4.0 | 3.5 | 4.0 | 3.5 | 3.5 | **3.70** | **PASS** |

### Evidence / identity / footprintProblem

Evidence: Section 7 — 2.5-storey basically rectangular house at
170 N. 5th St. facing east, brick fired from Rawlins clay (blond brick,
the nomination's stated distinction) on a raised stone foundation,
three two-storey slanted bays, wood trim/columns/sashes painted dark
brown, 1/1 double-hung windows with unequal sashes, plain brick heads
and rusticated stone lug sills, asymmetrical bell-cast gable/hipped
roofs with large pedimented cross gables over the bays and small
Palladian windows with wood keystones and stained centre sash, broad
eaves with modillions, three corbelled brick chimneys, single-storey
raised east porch with shallow hipped roof on paired Ionic columns on
brick pedestals and a shallow pediment asymmetrically on the south end
over the paneled door with sidelights. Stage 5 fixes verified in
render: walls/chimneys now blond/buff with dark-brown trim and porch
columns, paired columns on pedestals support the porch roof across
the east bay, porch pediment over the south-end door, windows read as
1/1 unequal sashes with no vertical mullion, gable windows tripartite
Palladians, chimney caps corbelled — the blond-brick/dark-trim
contrast now reads at render distance.

Identity: FIRM. Footprint `f94f9379-120d-4fd7-89d1-9a500c2f636e` named
'Charles E. Blair House', point-in-footprint, 238.9 m2 parallelogram
18.8x12.5 m at the documented address; exact name, point and address
converge. Anchor is the footprint ring vertex-mean, never the NRHP
point.

footprintProblem: `none` (single allowed value, as assigned). The
main-block/bay/porch split inside the parallelogram is estimated from
the photo, with bays/porch at the outline edges and roof overhangs
marginally beyond; that estimation caps footprint fit at 3.5.

### Largest remaining discrepancy

The blond brick still renders a shade dark/mustard-brown rather than
the pale buff of the nomination, window glazing is uniformly near-black
so sashes read as dark slabs, and the bell-cast eaves/modillion detail
is only hinted at; cast-iron fence, frame garage and scrolled chimney
brace rods remain documented omissions, and west/south window counts
are regular-rhythm estimates.

### Regression / detail check

No regression vs stage 3: hip/cross-gable assemblage, east/north bays,
raised porch, stone foundation, tall northeast chimney and regular
two-storey sash rhythm survive, and every directed fix (palette,
porch columns/pediment, 1/1 sashes, Palladians, corbelled caps) is
present without over-complication — windows stay regular, no spurious
detail added. PASS at 3.70; optional polish only: pale the brick
toward buff and lighten glazing.
