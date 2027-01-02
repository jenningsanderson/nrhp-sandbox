---
nrhp_ref: '86003020'
name: McPherson County Courthouse
state: south_dakota
county: McPherson
city: Leola
address: SD 10
gers_id: 202e6752-186a-4fb1-96c1-b87e013265ca
status: finished
held_reason: null
footprint_problem: null
lon: -98.93998232
lat: 45.723300315
eave_height_m: 11.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003020
sculpt: sculpt.py
anchor:
  lon: -98.93998232
  lat: 45.723300315
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json)
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000015000000f502fdcf2bbc58c02bf697dd93dc4640c06268d02bbc58c0f13f434992dc46408be2b08f29bc58c0f13f434992dc46408be2b08f29bc58c0099cb69091dc4640459847a327bc58c0099cb69091dc4640459847a327bc58c0269bbc1292dc46402ea4688a25bc58c092dbe51192dc46406444fd8925bc58c0ba826dc493dc4640a076532525bc58c0ba826dc493dc4640d516e82425bc58c006e6327f96dc4640d589157f25bc58c006e6327f96dc46400b2aaa7e25bc58c0714e362f98dc4640ce3637a627bc58c0714e362f98dc4640ce3637a627bc58c011d033ac98dc46408bf9b9a129bc58c0a68f0aad98dc46408bf9b9a129bc58c08e95f32098dc46401fb0bcf52bbc58c02355ca2198dc4640ea0f28f62bbc58c0d1a45e0196dc4640c60897442cbc58c0d1a45e0196dc4640906802452cbc58c02bf697dd93dc4640f502fdcf2bbc58c02bf697dd93dc4640
  bbox: [-98.940202, 45.7231923, -98.9397671, 45.7234093]
quality:
  verdict: PASS
  score: 3.60
  footprint_fit: 4.5
  massing_roof: 3.5
  openings_bays: 3.5
  features: 3.0
  materials: 3.5
  held_reason: null
  review_status: independent re-judge 81a3f36f-e636-4b00-9e32-1efbeb6546a0 2026-12-31 (stage 5, see JUDGE.md)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 86003020 - McPherson County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 5 beside itself; `rounds/stage-1..3.gltf` + `rounds/stage-5.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth -45) and visually compared with nomination photos/description. No generic generator, no photo textures. Status: **finished** (PASS, mean 3.60, independent re-judge 2026-12-31 stage 5, see JUDGE.md), publishable true.

## Evidence

NPS Text+Photos PDFs both 'not yet digitized' (cache placeholders). Substitute: American Courthouses description + NPS asset record (Renaissance, Buechner & Orth, 1928): three-story red brick/concrete, faces south, projecting centre sections, two stone columns 2nd-to-3rd story over entrance with eagle, flat roofline. Top candidate point-in-footprint score 90, detailed outline with projecting centres on all sides, accepted. Window rhythm inferred. No Mapillary used; attribution: courthouses.co description consulted.

Match: candidate GERS `202e6752-186a-4fb1-96c1-b87e013265ca` v2, score 90.0, distance 0.0 m, area 678.5 m2, Overture height 5.345062732696533. Anchor is footprint ring vertex-mean (closing vertex excluded), never the NRHP point. NPS PDFs cache-first in shared south-dakota-2026-12-31/nps-cache.

## Stages

1 Massing/footprint lock. 2 Openings/features per Section 7/photos. 3 Materials/refinement (candidate judged). Heights photo/nomination-estimated: eave 11.0 m, total 12.0 m.

## Gaps

Exact window counts/heights where nomination is silent are inferred and labelled in sculpt.py; judge should weigh footprint/identity notes above.

## Judge (2026-12-31, independent, agent 12a58003-bb72-4c4f-97bf-e39eb45559d5)

Scores massing/roof 3.5, openings/bays 2.5, features 2.5, materials 3.5, footprint fit 4.5; mean 3.30; verdict **HELD**. Largest discrepancy: Projecting centre sections on N/E/W are huge blank brick slabs; north windows are placed on the recessed plane (y=10.21) so centre bays are hidden inside the projection, and south centre has no 2nd-floor windows behind the two stone columns. Eagle is an abstract block, not legible. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31, fix agent — not judge)

Windows moved onto the actual projecting-centre faces (N/E/W/S) with flank-plane windows separately; south centre given 2nd/3rd-floor openings between the two stone columns, a legible eagle (body, spread wings with raised tips, head, tail) over a dentilled entablature/balcony, and cornice dentils/frieze; string courses, base and cornice clipped edge-by-edge to the detailed outline (no rectangular bands floating past projections). Nomination still not digitized — rhythm remains inferred from the substitute description, cited in Evidence. Regression/detail: az -45/45/135/-135 checked, regular bays, columns 2nd-to-3rd story retained.

Clean final `sculpt.py` (no stage parameter) builds stage 5: `candidate.gltf` sha256 `f359e1853d40e87a19242b6637c15c2c65effbac68d6d757dc6a8618e0448552` = `rounds/stage-5.gltf` (hash-verified). `render.png` re-rendered and viewed. Quality scores above are the stage-5 independent re-judge scores (mean 3.60, PASS); stage-3 mean was 3.30. No index edits in this round.
