---
nrhp_ref: 82002309
name: Montrose City Hall
state: colorado
county: montrose
city: Montrose
address: 433 S. 1st St.
gers_id: 30884973-6bd4-478e-80bf-5a67c68bd786
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87535595416666
lat: 38.479476975000004
eave_height_m: 8.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002309
sculpt: sculpt.py
anchor:
  lon: -107.87535595416666
  lat: 38.479476975000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000005F61C1FD00F85AC0B80721205F3D43403ADE2E4503F85AC098F67244633D4340FE350F1604F85AC03F83972A623D4340E6F0A4E004F85AC0E54B039A633D4340750DE9A603F85AC07F38A341653D4340AA3418D904F85AC048A9DFE0663D4340A368D43208F85AC0B629C35D623D43405541560108F85AC02D18A600623D43408F368E580BF85AC02F58607E5D3D4340D1E39C7D0AF85AC0CB225EE85B3D43408BB6741607F85AC0E6B397C8603D43400879985107F85AC0E63DCE34613D434098C68A7505F85AC014FEB1B5633D434087191A4F04F85AC093C9A99D613D434027F73B1405F85AC0DA4D9594603D43404B8B9F6B04F85AC0A62666625F3D43403845ECB806F85AC03CF2AC495C3D4340BB96355607F85AC07D23BA675D3D4340F6D95C9008F85AC0E3361AC05B3D43401A8B016D06F85AC0C7E75FDC573D43401B1B704C05F85AC0F665C460593D434015A0B7C205F85AC0CCFA83375A3D43403407527303F85AC0B2AC45555D3D4340BD0402F802F85AC077DC4B755C3D43405F61C1FD00F85AC0B80721205F3D4340
  bbox:
  - -107.8756925
  - 38.4792438
  - -107.8750605
  - 38.4797021
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002309 — Montrose City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: vernacular Art Deco two-story red/yellow brick geometric cross/diamond patterns quoins battlement parapet flat roof curvilinear east parapet, multi-pane sash lugsills, arched south/east entrances.

## Match decision

score115 point-in+name+address margin98; 874m2.
Chosen GERS `30884973-6bd4-478e-80bf-5a67c68bd786` v2, score 115.0, dist 0.0 m,
area 874 m², margin 98.3, sources OpenStreetMap, Overture height None, name 'Montrose City Hall', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Montrose City Hall'"].
Anchor = footprint ring vertex-mean (-107.87535595416666, 38.479476975000004), never the NRHP point [-107.87527789399996, 38.47940013300007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 48.1×33.9 m block (u at 42.3°, front +v), flat roof, 2 stories.
2. Openings/features: 8 front/back bays, 7 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 8.2 m / total 9.2 m — two-story form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 82002309 Montrose City Hall (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2/3.5/3 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: Art Deco cross/diamond brick patterns, battlement/curvilinear parapets and arched entrances absent; plain slab with tiny windows
footprintProblem: none
