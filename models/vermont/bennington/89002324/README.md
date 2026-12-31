---
nrhp_ref: '89002324'
name: Manley--Lefevre House
state: vermont
county: Bennington
city: Dorset
address: Dorset West Rd., Town Hwy. 1
gers_id: 4605b0a1-3227-4d57-a439-b9f2afb417fc
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Shrunk/lowered/set-back
  additions in wall material, pale ashlar marble, both gable fanlights, dressed sills/lintels and sidelighted
  door surround address the stage-3 dominating-additions/dark-marble discrepancy; still held because additions
  remain large blank flanking masses, front ranked windows are sparse/occluded in the render, a chimney
  reads detached, and Sec.7 continuation is absent from the PDF so detail remains under-documented.
lon: -73.08766247333332
lat: 43.23001420666667
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002324
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Shrunk/lowered/set-back
    additions in wall material, pale ashlar marble, both gable fanlights, dressed sills/lintels and sidelighted
    door surround address the stage-3 dominating-additions/dark-marble discrepancy; still held because
    additions remain large blank flanking masses, front ranked windows are sparse/occluded in the render,
    a chimney reads detached, and Sec.7 continuation is absent from the PDF so detail remains under-documented.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: footprint (429m2, 39.7m long) merges original house with 20th-century additions; Overture
  height 3.0m is bogus; NRHP point 353m from named footprint
sculpt: sculpt.py
anchor:
  lon: -73.08766247333332
  lat: 43.23001420666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000a6756561994552c0905e1e7c729d454041576cdd974552c00c8e379e749d4540b7989f1b9a4552c0345d9901789d4540fd101b2c9c4552c017505e1a759d4540fe86e4bf9b4552c0b961ca76749d4540971128ac9e4552c0a9eedb5a709d4540f74a0ff99d4552c074f5be4c6f9d4540689027ee9d4552c08cdb68006f9d4540680355489e4552c09e32ed516e9d4540680355489e4552c00f64986e6d9d4540d9d53fe39d4552c0d4efc2d66c9d4540861f9c4f9d4552c0c8b7d2c66c9d45403f0345879b4552c08c378d486f9d45405787927f9c4552c0d8fcaebe709d4540b1c1c2499a4552c0952fc3da739d4540a6756561994552c0905e1e7c729d4540
  bbox:
  - -73.0878096
  - 43.2298821
  - -73.0873941
  - 43.2302248
publishable: false
---

# 89002324 — Manley--Lefevre House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 a979a2e7a49337dfe8125a2e996c1b75), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- c.1820 Federal house of ashlar marble quarried behind site: 2-story simple box, side-gabled roof, unadorned cornice, semi-circular fanlights in gable ends, dressed marble sills/lintels/door surrounds (Sec.8; Sec.7 continuation not in PDF).
- Five ranked double-hung windows front facade, sidelights at entrance, interior chimneys; extensive marble use and 20th-century additions/formal garden by Eugene Lang/Charles Downing Lay.

## Match decision

matched by exact name + polygon-overlap 1.00, score 55.0. Footprint problem: footprint (429m2, 39.7m long) merges original house with 20th-century additions; Overture height 3.0m is bogus; NRHP point 353m from named footprint.
Anchor = footprint ring vertex-mean (-73.08766247333332, 43.23001420666667), never the NRHP point.
Eave 7.2m, total 10.0m; Overture height 2.958660364151001.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3.0,
openings_bays 3.0, features 2.5, materials_color 3.0,
footprint_fit 3.0). Largest discrepancy: 20th-century additions are symmetric trim slabs flanking/dominating the c.1820 marble box (total ~36.5m); only one gable fanlight arch, dressed marble sills/lintels/door surrounds absent, marble reads dark grey-brown; Sec.7 continuation not in PDF, so detail is under-documented.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): 20th-century additions shrunk, lowered and set back in wall material so they no longer dominate the c.1820 marble box as symmetric trim slabs, marble lightened from dark grey-brown to pale ashlar, semicircular fanlights added in both gable ends, dressed marble sills/lintels on the front windows and a dressed door surround with sidelights. Sec.7 continuation remains absent from the PDF, so detail stays under-documented and flagged.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 a979a2e7a49337dfe8125a2e996c1b75). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
