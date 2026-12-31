---
nrhp_ref: '74000455'
name: Arizona State Capitol Building
state: arizona
county: maricopa
city: Phoenix
address: 1700 W. Washington St.
gers_id: d586ff6c-157d-4b14-af1f-7c55452390b5
overture_version: 1
status: finished
held_reason: null
lon: -112.09713911
lat: 33.44812338
eave_height_m: 14.5
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000455.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000455.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000455
sculpt: sculpt.py
anchor:
  lon: -112.09713911
  lat: 33.44812338
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000007ac8efc833065cc0794d599764b94040d260095a37065cc014121f8e64b9404037853a5137065cc0c972124a5fb94040ba9168b837065cc0db53cd075fb9404083b751ae3a065cc0a09740005fb9404035d5eeb23a065cc0384a5e9d63b94040ecd1657b3e065cc03e4f4d9363b9404010351b753e065cc0d06394675eb940406938656e3e065cc0e48409a359b94040d4788e6d3e065cc099e5fc5e54b9404083b751ae3a065cc093e00d6954b9404035d5eeb23a065cc0def5e34059b940405b892fc937065cc0b576363f59b940409ca96b4837065cc01afa27b858b940406709d74837065cc0526749db53b94040451152b733065cc0b7a283e453b94040f72eefbb33065cc0fcb26ac658b940405d250e8f33065cc0917241c758b94040f2e4e48f33065cc043bb54b659b94040b6700ff832065cc06d3a02b859b94040698eacfc32065cc05342b0aa5eb9404086bbc4a233065cc029c302a95eb94040511b30a333065cc08ee497665fb94040fd4ae7c333065cc08ee497665fb940407ac8efc833065cc0794d599764b94040
  bbox:
  - -112.0975636
  - 33.4478716
  - -112.0968609
  - 33.4483823
publishable: true
footprint_problem: complex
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000455 — Arizona State Capitol Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features), `stage-5.gltf` (fix round, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
Arizona State Capitol Ionic/Federal Greek classicism, malapai rock, iron/tin cornice-roof, dome topped 16ft winged-victory statue facing front, H-plan wings (Section 7 + Photos). East block modelled as rotunda front, west wing + link within H footprint. NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `d586ff6c-157d-4b14-af1f-7c55452390b5` v1, score 58.2, dist 2.4 m,
area 2684 m2, name Arizona State Capitol. score58.2 dist2.4 name Arizona State Capitol margin37.
Anchor = footprint ring vertex-mean (-112.09713911, 33.44812338), never NRHP point [-112.097159896, 33.448233849000076].
Held/identity: identity confident; later wings in footprint flagged, dome/statue simplified not spire.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE stone, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 14.5 m / total 26.0 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.
5. Fix round (stage-5 = candidate): grey cone replaced by shallow saucer dome (stepped rings on drum + lantern) topped by winged-victory figure (dress/torso/head, torch arm, wreath arm, spread swept wings; not cone+slab cross, not spire); east portico hip roof replaced by pediment on Ionic columns with capitals/entablature/tympanum; secondary elevations given regular openings. Complex/later-wings cap remains; no GERS/footprint/anchor change.

## Judge reviews

# Judge — 74000455 (Maricopa, tranche az8-4)

Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: dome is a grey cone on a drum and the winged-victory statue is a trim slab cross, not the shallow saucer dome topped by a winged female figure in the photo; east portico has a hip roof, not a pediment
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: H-plan massing within the footprint (model 65.1x56.6m vs footprint 65.3x56.5m) with east rotunda block, link and west/later wing, malapai-rock stone TEXTURE/tan palette, iron/tin grey roofs, regular arch/rectangular strip-panel openings on the east front and band cornices. Secondary elevations are sparse: link has no openings, west wing only west upper openings, south/north upper only. Statue is correctly attempted as a figure on the dome (not a spire) but reads as a slab cross; Ionic columns/pediment of the portico are thin porch posts under a hip roof.

Regression/detail check: Regression/detail: bay rhythm regular, dome/statue silhouette is the defining-feature failure, no invented signage. Later wings in footprint flagged complex. candidate==stage-3 hash verified.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: east portico pediment/columns are low and small against the photo's tall portico, dome is stepped rings, and footprint is complex with later west wing
footprintProblem: complex

Critique: Stage-5 front/opposite renders verify shallow saucer dome (stepped rings on drum plus lantern, was grey cone) topped by winged-victory figure with dress/torso/head, torch/wreath arms and spread swept wings -- a figure, not cone/slab-cross/spire, matching Section 7/photo -- and east portico pediment on Ionic columns with capitals/entablature/tympanum (was hip roof). H-plan massing bbox 65.2x56.6m h26.0m fits footprint, regular arch/rectangular openings now on secondary elevations too, malapai stone TEXTURE/tan palette and grey roofs judged from README/sculpt.py (renderer ignores TEXTURE).
Regression/detail check: vs stage-3 dome/statue/portico silhouette fixed, bay rhythm regular, no invented signage; candidate==stage-5 hash verified. Complex cap reflected in footprint score, pass bar met exactly.
