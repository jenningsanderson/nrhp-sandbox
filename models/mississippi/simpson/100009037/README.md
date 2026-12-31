---
nrhp_ref: '100009037'
name: Mendenhall Hotel and Revolving Tables Restaurant, The
state: mississippi
county: simpson
city: Mendenhall
address: 100 Wm. Gerald Morgan Memorial Dr.
gers_id: d7a62d54-294c-4571-93e4-ea8da000aac1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.8701671
lat: 31.9595968
eave_height_m: 7.2
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009037
sculpt: sculpt.py
anchor:
  lon: -89.8701671
  lat: 31.9595968
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002ed85768b17756c06c335f6facf53f40302c7fbead7756c0b5eb94fda9f53f4036be405aad7756c05e8da2bdb0f53f4021698187b37756c0c1feebdcb4f53f40d33bcbe2b47756c07a2cc7759df53f405dfa97a4b27756c05deb41f79bf53f406f7f2e1ab27756c02843554ca5f53f40181527adae7756c059e7ce02a3f53f40951f0258ae7756c0f1097ec0a8f53f4076ccd47fb17756c0327d0adbaaf53f402ed85768b17756c06c335f6facf53f40
  bbox:
  - -89.8704154
  - 31.9594111
  - -89.8699556
  - 31.959791
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009037 — Mendenhall Hotel and Revolving Tables Restaurant, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NOT DIGITIZED: NPS Text/Photos PDFs are 1,965-byte placeholders. Substitute web evidence (Mississippi Heritage Trust 10 Most, searched 2026-12-31): opened 1915, original two-story white wood-frame hotel/restaurant with covered front porch and second-floor balcony, 1926 three-story brick addition attached, dark roof. Modelled as white frame block + taller brick block + rear wing inside the merged footprint; bay counts/colours beyond that are inferred.

## Match decision

Chosen GERS `d7a62d54-294c-4571-93e4-ea8da000aac1` v4, score 66.9, dist 3.1 m,
area 1005.2 m², sources Microsoft ML Buildings. Score 66.9, dist 3.1m, polygon-overlap 1.00; 1,005.2m2 merged/complex footprint (hotel+addition+rear wings), margin 20.2 over small outbuildings south. Footprint is merged/oversize relative to either block alone.
Anchor = footprint ring vertex-mean (-89.8701671, 31.9595968), never the NRHP point
(-89.87006431675661, 31.959494847484702).

## Model / stages / palette / heights

1. Massing: footprint-rooted 43×42 m frame (u at -12°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.2 m / total 12.2 m from nomination/photo
proportion. Held/identity flags: not-digitized nomination; merged complex footprint; bay rhythm inferred. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Merged-footprint blocks shrunk to defensible hotel scale (white frame 16x16 m, brick addition 14x17 m, rear wing 16x10 m; extents ~30x29 m vs 43x42 m), roofs raised from slabs to true hips, invented bay grids reduced (5 white / 4 brick front bays) and labelled inferred, one chimney removed, rear windows added sparsely. Footprint remains merged (hotel+addition+rear wings) and nomination not digitized - bay counts/porch depth still need dated photos; footprintProblem merged stands. Regression/detail: porch/balcony retained at reduced depth.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Mendenhall Hotel and Revolving Tables Restaurant (100009037)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 2.5
- Openings/bays: 2.5
- Features: 2.5
- Materials/colour: 3
- Footprint fit: 2

Final scores: 2.5/2.5/2.5/3/2 = 2.50
Verdict: HELD
footprintProblem: merged

Largest discrepancy: The model fills a 1,005 m2 merged footprint with two oversized blocks (43x42 m extents) under flat hip slabs; the white frame hotel block is dwarfed by a blank-walled brick block and neither reads at hotel scale.

## Evidence comparison

Not-digitized nomination; README substitute evidence (Mississippi Heritage Trust): 1915 two-story white frame hotel/restaurant with covered front porch and second-floor balcony, 1926 three-story brick addition, dark roof. Those elements are nominally present (porch/balcony columns and rail, brick accent block, rear wing) but bay counts are invented regular grids, side/rear walls are largely blank, roofs overlap as slabs, and the footprint is explicitly merged (hotel+addition+rear wings), so footprint fit cannot pass. White/brick/dark-roof palette is the strongest element.

## Specific fix instructions

1. Split the merged outline into defensible hotel/addition/rear-wing volumes at documented scale, or record the footprint as merged and shrink both blocks to photo proportions.
2. Get dated photos/nomination for bay counts, porch/balcony depth and roof form; do not present the invented regular bays as evidence.

## Regression / detail pass

Window regularity is invented and uniform across both blocks; silhouette (two slab roofs, blank brick flank) does not match a porch-fronted frame hotel with brick addition.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/2.5/3/3/2 = 2.70
Verdict: HELD
Largest discrepancy: Merged 1,005 m2 footprint (hotel+1926 brick addition+rear wings) with not-digitized nomination: bay grids remain invented and the brick flank is still largely blank, despite smaller blocks and true hip roofs.
footprintProblem: too-big

Regression/detail pass: Stage-5 vs stage-3: extents shrunk and slab roofs replaced, no added ornament; invented regular bays remain a complexity-without-evidence defect.
