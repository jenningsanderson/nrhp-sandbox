---
nrhp_ref: '81000239'
name: Grundy County Courthouse
state: iowa
county: Grundy
city: Grundy Center
address: 706 G Ave. (Grundy Ave. between 7th & 8th Sts.)
gers_id: c778a680-ab89-41d9-a487-d4a88425ee37
status: held
held_reason: "Tower/pavilion now read, but main hip still dominates as a saturated red slab and clock disc reads blue/token; reassigned outline merges tower/curved bay and straightens north front."
footprint_problem: wrong-shape
lon: -92.77327287
lat: 42.3610037
eave_height_m: 11.0
total_height_m: 23.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000239
  nomination_digitized: true
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.0, footprint_fit: 3.0}
  footprint_problem: wrong-shape
  held_reason: "Tower/pavilion now read, but main hip still dominates as a saturated red slab and clock disc reads blue/token; reassigned outline merges tower/curved bay and straightens north front."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.77327287
  lat: 42.3610037
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000160000009669ea2b7e3157c066be839f382e45406bb35659803157c0fb7d5aa0382e45403513c259803157c0617d4d20362e4540002b76ea803157c0617d4d20362e4540ca8ae1ea803157c074925275342e454000732d5a803157c0dfd27b74342e4540cad2985a803157c0db9145f5312e4540070ec3a27d3157c046d26ef4312e4540f574bf547d3157c022e2e654322e4540af2a56687b3157c08d221054322e4540af2a56687b3157c0df2ea0bc342e45407457c04e7b3157c0a3a025d9342e4540eba1c7397b3157c0a3ce37fd342e454062ecce247b3157c0686ecf3d352e454050afef1e7b3157c068caf385352e4540df69d7297b3157c026659cd0352e4540795caf447b3157c07fc40a12362e4540cd881c6c7b3157c0a36cdb41362e4540088ac4a97b3157c0fc9d375f362e45405c881fad7b3157c049916bf9372e454060c9552c7e3157c0781508f1372e45409669ea2b7e3157c066be839f382e4540
  bbox:
  - -92.7734935
  - 42.3608995
  - -92.7731397
  - 42.3611031
publishable: false
---

# 81000239 - Grundy County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

Nomination Section 7 read: 1891-93, Kramer & Zoll architects, Seeley Son & Co. builders; stone Richardsonian Romanesque, 'clock tower is a prominent feature; its slender form balances the otherwise weighty mass'; tile roof replaced 1957, entrance tympana/transoms filled. Photos viewed: raised basement, two main stories, west pavilion projecting with pyramidal roof and third-story stone front, arched central entry, paired arched windows, gabled dormer, curved bay, slender clock tower with peaked red roof at NE. REASSIGNED match: top candidate 18c1c099 (120 m2, 7.2 m from NRHP point) is a fragment/other building; candidate c778a680 is named 'Grundy County Courthouse', 530.7 m2, height 12.53 m, centroid 42.3610,-92.7733 matching published courthouse coordinates/address 706 G Ave.; NRHP point is ~290 m SE in error. Evidence converges, reassignment recorded. footprintProblem: reassigned outline merges tower and curved east bay into the main polygon and straightens the north front; tower/bay modelled from photos within/against that outline.

Footprint: Overture 2026-12-16.0 GERS `c778a680-ab89-41d9-a487-d4a88425ee37` v2,
530.7 m2. Anchor is the footprint ring vertex-mean
(-92.77327287, 42.3610037), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination digitized at NPS pdfhost: true
(Text/Photos PDFs fetched cache-first and read/viewed).

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 2.80 (massing/roof 2.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 3.0); footprint_problem: wrong-shape; status: held. Largest discrepancy: Clock tower is a short stubby block with pyramidal cap; photos/Section 7 show a slender prominent tower roughly twice the eave height balancing the mass. West projecting pavilion with pyramidal roof/third-storey stone front is missing; main hip roof dominates. Reassigned named outline merges tower/curved bay and straightens north front. Fixes: Rebuild slender clock tower to photo height with clock faces and peaked roof; add west pavilion + gabled dormer; reduce main-roof dominance. Regression/detail: Arched paired windows regular; curved bay present; silhouette failure is tower proportion (detail pass), not window regression. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Rebuilt clock tower slender and projecting at NE (3.7x4.4 m to 19.6 m, peaked roof to total, corner pilasters, belfry arches, large clock discs at 16.3-18.6 m on N/E); west pavilion given third-storey stone front with arched windows and its own pyramidal roof (centred on pavilion); main hip ridge lowered 13.8->13.2 m. Wall colour factor now written. Regression: arched windows regular; tower/pavilion/dormer/curved-bay silhouette verified against Section 7/photos. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.0, footprint fit 3.0); footprint_problem: wrong-shape; status: held; publishable: false. Prior mean 2.80 (+0.40). Largest discrepancy: Tower/pavilion now read, but main hip still dominates as a saturated red slab and clock disc reads blue/token; reassigned outline merges tower/curved bay and straightens north front. Fixes: Desaturate/lower main hip, add dormers/banding, make clock faces pale with hands; verify curved-bay/north-front geometry. Regression/detail: Improved massing (+1.0) and features (+1.0): slender tower with clock/belfry and west pavilion pyramidal roof. Arched windows regular; roof colour/dominance is remaining detail error, no window regression. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
