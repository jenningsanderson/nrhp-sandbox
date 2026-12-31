---
nrhp_ref: '16000681'
name: General Sales Company Warehouse
state: arizona
county: maricopa
city: Phoenix
address: 515 E. Grant St.
gers_id: 28513459-dcd0-42a6-86bc-b027e960a8ec
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06704524
lat: 33.43987316
eave_height_m: 6.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000681.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000681.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000681
sculpt: sculpt.py
anchor:
  lon: -112.06704524
  lat: 33.43987316
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001600000008f30d3b42045cc0d45c137761b8404091042b9842045cc08caa155c62b840403b504c8347045cc0e0a8705f62b8404005b0b78347045cc08db04dcf60b84040a49b0eae4a045cc04befd1d160b84040da3ba3ad4a045cc06e63586a62b840401f4c8a8f4f045cc09ee7f46162b8404066ca3d1350045cc07b59c97d61b8404007abfb1150045cc05e57827b54b84040ba86191a4f045cc05e57827b54b840400d85741d4f045cc0d734ef3845b84040b43fab274e045cc0d734ef3845b84040145fed284e045cc0bcbd5aa43fb84040678ef6894d045cc027fe83a33fb84040c6ad388b4d045cc07db262b83ab840403e5700f84c045cc07db262b83ab8404008b76bf84c045cc02545bf1138b840409450fa4248045cc0d146640e38b840402abd80a845045cc01d6272593bb8404096d86b3043045cc069215c5c3eb84040610d614642045cc0dfd5bcf440b8404008f30d3b42045cc0d45c137761b84040
  bbox:
  - -112.0673874
  - 33.4392107
  - -112.0665424
  - 33.4405034
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000681 — General Sales Company Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features), `stage-5.gltf` (fix round, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1946 General Sales Warehouse 300x220ft, one-story wings + two-story central block, symmetrical central-block-and-wings, brick/concrete/steel, flat/parapet industrial, small shop building SW (Section 7). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `28513459-dcd0-42a6-86bc-b027e960a8ec` v1, score 90.0, dist 0.0 m,
area 9758 m2, name None. score90 point-in-footprint; MERGED 9758m2 vs documented 6131m2.
Anchor = footprint ring vertex-mean (-112.06704524, 33.43987316), never NRHP point [-112.06699999999995, 33.43990000000008].
Held/identity: identity_held merged shrink documented 91x67m modelled 68x92m rotated within footprint; shop not separate.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE brick, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 6.0 m / total 10.6 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.
5. Fix round (stage-5 = candidate): symmetrical central-block-and-wings about u=8 (26 m wings each, was 18/28 m asymmetric; symmetric north/south openings), small SW shop building modelled (flat pale roof, door/windows); central windows north second story only per nomination. Merged-footprint cap remains; no GERS/footprint/anchor change.

## Judge reviews

# Judge — 16000681 (Maricopa, tranche az8-4)

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: merged footprint (9758m2 vs documented 6131m2) with the 91x67m warehouse rotated/shrunk to 68x92m inside it; wings are asymmetric (18m vs 28m) against the documented symmetrical central-block-and-wings
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: One-story wings flanking a two-story central block, brick TEXTURE/palette, pale flat roofs inset behind parapets and industrial strip-panel openings north/east/west capture the type. South elevation sparse (three large doors), small SW shop building not modelled separately, central-block openings only on the north front, and the model leaves the southern ~45m of the merged footprint empty while reaching the north edge. Accent is dark glass/doors only; bands read as parapet coping.

Regression/detail check: Regression/detail: bay rhythm regular, no detached features; symmetry/merged placement are the failures. candidate==stage-3 hash verified.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: merged footprint (9758m2 vs documented 6131m2) with warehouse rotated/shrunk inside it remains; symmetric model plus SW shop extends bbox to 68.3x108.6m and openings read sparse/small on long elevations
footprintProblem: merged

Critique: Stage-5 front/opposite renders verify symmetrical central-block-and-wings about u=8 (26m wings each, was 18/28m asymmetric), symmetric north/south openings, central windows north second story only per nomination, and small SW shop building modelled with flat pale roof and door/windows. Brick TEXTURE/palette and pale flat roofs inset behind parapets judged from README/sculpt.py (renderer ignores TEXTURE, walls pale in render); industrial strip panels regular in code.
Regression/detail check: vs stage-3 symmetry/shop fixed, no detached features or invented signage, bay rhythm regular; candidate==stage-5 hash verified. Merged cap honest, footprint below pass bar.
