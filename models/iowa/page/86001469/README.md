---
nrhp_ref: '86001469'
name: McCoy Polygonal Barn
state: iowa
county: Page
city: Hepburn vicinity
address: Off US 71
gers_id: 34958209-9e20-475c-9ef7-4d9d1f1b1028
status: held
held_reason: "Independent re-judge stage-5: hex barn/monitor improved but GERS rectangle merges barn with excluded west shed; shed still dominates length, split/rotation estimated."
footprint_problem: too-big
lon: -94.98628596
lat: 40.86521426
eave_height_m: 3.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001469.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001469.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001469
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_problem: too-big
  held_reason: "Independent re-judge stage-5: hex barn/monitor improved but GERS rectangle merges barn with excluded west shed; shed still dominates length, split/rotation estimated."
  review_status: "independent re-judge (not sculptor), 2026-12-31 stage-5"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.98628596
  lat: 40.86521426
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000c647d5c020bf57c01aa9520ec16e4440784e69b320bf57c09f9916abbc6e4440159568241dbf57c0a5cc17c5bc6e44402dee3f321dbf57c08b1c7d27c16e4440c647d5c020bf57c01aa9520ec16e4440
  bbox: [-94.986374, 40.865133, -94.986154, 40.86527]
publishable: false
---

# 86001469 - McCoy Polygonal Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (fix round = candidate; stage 4 was
the judge gate, no model). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held, HELD** — stage-5 fix applied,
held pending independent re-judge (stage-3 scores below unchanged, not re-scored). Nomination Text+Photos PDFs fetched cache-first, sequentially paced
from NPS pdfhost (no 429), read/viewed; Mapillary not needed.

## Evidence (nomination description read; photos viewed)

- Inventory: 6-sided barn, circular interior, ~30 ft diameter, shiplap walls, balloon frame, hog/sales pavilion; 6-sided monitor with 12 windows; boundary is a 50-ft circle excluding attached shed to west. Photos: white hexagonal lower storey, wide low-pitch hip roof, large windowed monitor with pyramidal cap and finial, big sliding door, small square windows, gabled shed attached west.

## Match decision

Top candidate 34958209 score 38.5, dist 1.5 m, 272.2 m2. Rectangle cannot be the polygonal plan alone; it merges barn+shed. Modelled documented hex form east, shed plain west, anchor unverified. **footprint_problem: too-big** (vocab only). Anchor unverified.

## Stages

1. Massing: principal volumes/roof forms per evidence above, rooted in the
   Overture footprint frame (anchor = ring vertex-mean).
2. Openings/features: doors, windows, bays, tower/monitor/porch features.
3. Materials/refinement: bands/cornice/trim, palette below. Judged stage 3, HELD (JUDGE.md).
4. Judge gate (no geometry change). 5. Fix round per JUDGE.md largest discrepancy = candidate, held pending re-judge.

## Palette / heights

Wall [0.92, 0.9, 0.85, 1], roof [0.38, 0.34, 0.3, 1], accent [0.22, 0.2, 0.18, 1], texture clapboard.
Eave 3.2 m, total 7.9 m (documented size / photo proportion).

## Gaps

- Barn/shed split and hex rotation estimated from photo; diameter reading from inventory OCR (~30 ft) should be verified against the PDF image; door compass assumed south-east.
- GERS outline is an 18.6x15.1 m rectangle (272 m2) covering the 6-sided barn plus the attached west shed excluded from the boundary; hexagonal barn modelled at documented ~30 ft diameter in the east part, shed plain, split estimated.

## Same-agent self-review (2026-12-31, sculptor; independent judge owed)

Verdict **HELD**, mean 3.10 (massing/roof 3.5, openings/bays 3.0,
features 3.5, materials/color 3.5, footprint fit 2.0);
footprint_problem: too-big; status: held; publishable: false.
Largest discrepancy: GERS outline is an 18.6x15.1 m rectangle (272 m2) covering the 6-sided barn plus the attached west shed excluded from the boundary; hexagonal barn modelled at documented ~30 ft diameter in the east part, shed plain, split estimated.
Regression/detail: openings kept regular per nomination bay counts; silhouette
features checked against text/photos (no invented spires/statues/signage).

## Stage-5 fix (2026-12-31, per independent JUDGE.md; held pending re-judge)

Shed subordinated (lower/narrower, ridge 3.35 m); lower hip rebuilt as low hex-aligned facets (eave 3.2 m to monitor 4.65 m); monitor shrunk to r=2.15 m, 4.55-6.05 m, with 12 regular 0.48 m windows; cupola finial. Footprint still merges barn+excluded shed (too-big), split estimated.

Rebuilt `candidate.gltf` (= `rounds/stage-5.gltf`), re-rendered `render.png`
and visually verified against the judge's largest discrepancy / NPS cache
photos. No new scores claimed; status held, publishable false. NPS cache
only, no Overpass, no index/county files touched.

## Independent Re-Judge — 2026-12-31 stage-5 (not sculptor)

Judge viewed stage-5 `render.png` (candidate = rounds/stage-5.gltf verified),
README evidence, and NPS nomination photo/text from cache
`iowa-2026-12-31/nps-cache/` (cache-first, no fetch, no Overpass).
Pass bar: mean ≥3.5, no category <3, footprint fit ≥3.

- Scores: massing_roof 3.5, openings_bays 3.0, features 3.5, materials_color 3.5, footprint_fit 2.0
- Mean: 3.10
- Verdict: **HELD**; status: held; publishable: false
- footprint_problem: too-big
- Held reason: Independent re-judge stage-5: hex barn/monitor improved but GERS rectangle merges barn with excluded west shed; shed still dominates length, split/rotation estimated.
- Largest discrepancy: Low hex hip, smaller 12-window monitor and finial now match photo, but modelled west shed remains longer/larger than listed barn and footprint merges excluded shed.
- Regression/detail: Monitor windows regular; small square openings sparse and door infill triangulated/irregular. Finial correct, no invented signage. No regression vs stage-3; proportion/footprint defect remains.
- Review status: independent re-judge (judge was not sculptor)
