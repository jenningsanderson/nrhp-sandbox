---
nrhp_ref: '16000071'
name: Boomer, Jorgine, House
state: arizona
county: maricopa
city: Phoenix
address: 5808 N. 30th St.
gers_id: 1e5c41e9-060e-4883-8044-2214b45fa530
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01712596
lat: 33.52254444
eave_height_m: 5.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000071
sculpt: sculpt.py
anchor:
  lon: -112.01712596
  lat: 33.52254444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000004d7853db17015cc0b5de6fb4e3c24040e8f4616218015cc09763682be5c24040ff4701fd19015cc031282e22e5c24040ff4701fd19015cc0f8d96dbce0c24040ed5575a018015cc0bd4bf3d8e0c24040ff1f274c18015cc0284a9ddbdfc24040c5c5f6ff16015cc0b5de6fb4e3c240404d7853db17015cc0b5de6fb4e3c24040
  bbox:
  - -112.0172112
  - 33.5224566
  - -112.0170288
  - 33.5226187
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000071 — Boomer, Jorgine, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features), `stage-5.gltf` (fix round, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1953 Frank Lloyd Wright Jorgine Boomer House, two-story 1400sqft irregular, steep roof, large north window, desert rubble stone lower + horizontal redwood above, central stone chimney, floor-to-ceiling master windows (Section 7). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `1e5c41e9-060e-4883-8044-2214b45fa530` v5, score 90.0, dist 0.0 m,
area 196 m2, name None. score90 point-in-footprint margin66.
Anchor = footprint ring vertex-mean (-112.01712596, 33.52254444), never NRHP point [-112.01715499999995, 33.522591000000034].
Held/identity: identity confident; diagonal SE wing approximated.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE stone, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 5.8 m / total 9.2 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.
5. Fix round (stage-5 = candidate): two documented palettes -- rubble-stone lower floors (wall/stone TEXTURE) vs horizontal redwood upper siding (trim material recoloured redwood [0.52,0.30,0.20] in sculpt.py main(), siding shadow ledges, redwood gables); diagonal wing flat prism cap replaced by true pitched roof to a diagonal ridge, floating south opening moved to wing north wall; north tall windows lowered below eave + seated gable window; stone chimney rebuilt. No GERS/footprint/anchor change.

## Judge reviews

# Judge — 16000071 (Maricopa, tranche az8-4)

Scores: 3/3/3/2.5/4 = 3.10
Verdict: HELD
Largest discrepancy: desert rubble stone lower floors and horizontal redwood upper siding are collapsed into one stone TEXTURE/palette, and the diagonal SE wing is a flat-capped prism with triangular roof shards
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Steep gabled two-story block, large north tall windows, central stone chimney and irregular diagonal wing are present and bbox 16.9x17.9m matches footprint, identity point-in-footprint. But north openings run 3.2-7.4m into the gable as bowtie-sharded dark panels, west/south elevations are sparse, the wing prism cap is a flat roof-material slab with a floating-looking south opening on its diagonal edge, and chimney shards through the roof in front view. Single tan-brown wall colour cannot show stone-vs-redwood contrast that defines the Wright house; accent is very dark glass.

Regression/detail check: Regression/detail: window rhythm regular in code; defining material contrast and wing roof form are the failures. No detached dormers/vigas. candidate==stage-3 hash verified.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Final scores: 3/3/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: central rubble-stone chimney is largely buried in the steep roof (only cap shows in renders) and diagonal wing pitched roof reads as an oversized slab over partly hidden walls; east elevation blank
footprintProblem: none

Critique: Stage-5 front/opposite renders verify two palettes -- stone lower floors (wall/stone TEXTURE, pale in render as renderer ignores TEXTURE) vs redwood upper siding/gables (trim recoloured [0.52,0.30,0.20] in sculpt.py main(), siding ledges) -- and diagonal wing now has a true pitched roof to a diagonal ridge, floating south opening moved to wing north wall, north tall windows lowered below eave with seated gable window. Bbox 16.9x17.9m matches footprint, identity point-in-footprint. But steep gabled massing still simplifies Wright's sloping roof planes, north openings bowtie-shard in painter render (rectangular in code), and chimney/window-wall identity is weak.
Regression/detail check: vs stage-3 material contrast and wing roof improved, no invented signage/ornament; candidate==stage-5 hash verified. Mean below pass bar despite footprint fit.
