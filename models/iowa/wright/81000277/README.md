---
nrhp_ref: '81000277'
name: Wright County Courthouse
state: iowa
county: Wright
city: Clarion
address: Central Ave.
gers_id: 7c0410eb-ab52-449c-a5da-3448f0c7d4d5
status: finished
held_reason: null
footprint_problem: none
lon: -93.73225508
lat: 42.73208211
eave_height_m: 11.0
total_height_m: 24.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000277
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge (not sculptor), 2026-12-31 stage-5"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.73225508
  lat: 42.73208211
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 5
  footprint_wkb_hex: 0103000000010000000b0000008bf4ec03da6e57c0b91567b1b95d4540346b84d9df6e57c0b33e8adfb95d4540e79f2af0df6e57c0fd1cd59fb35d4540e6406a6ee06e57c0511b30a3b35d4540b7bccd76e06e57c0644ada43b15d45405ed6c402df6e57c040d01b38b15d4540a0974000df6e57c05d2b4602b25d4540deaa9097da6e57c0877ce1dfb15d4540efd0668bda6e57c050430a54b55d4540962cdd13da6e57c0fd44af50b55d45408bf4ec03da6e57c0b91567b1b95d4540
  bbox: [-93.73245, 42.731971, -93.732057, 42.732235]
publishable: true
---

# 81000277 - Wright County Courthouse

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

- Inventory: 1891-92, W.R. Parsons & Son, brick on gray stone base, three stories, clock tower considerably higher above multi-gabled roof, castle-like turrets around entryways, very large polygonal projection at rear, front entrance recessed in one-story projecting pavilion with stone roof, balustrade and semicircular bay to one side, medieval elements, bracketed eaves, gable ends slight cornice returns, large lunette windows in gable ends (filled), aluminum sash. Photo: red-brick 3-storey block, steep cross gables, central clock tower with pyramidal cap, arched windows, stone banding.

## Match decision

Top candidate 7c0410eb point-in-footprint score 90, 779.6 m2, Overture height 14.4 m; outline 32.2x29.2 m with SW lobe taken as polygonal projection. **footprint_problem: none** (vocab only). Anchor unverified.

## Stages

1. Massing: principal volumes/roof forms per evidence above, rooted in the
   Overture footprint frame (anchor = ring vertex-mean).
2. Openings/features: doors, windows, bays, tower/monitor/porch features.
3. Materials/refinement: bands/cornice/trim, palette below. Judged stage 3, HELD (JUDGE.md).
4. Judge gate (no geometry change). 5. Fix round per JUDGE.md largest discrepancy = candidate, held pending re-judge.

## Palette / heights

Wall [0.6, 0.4, 0.29, 1], roof [0.33, 0.32, 0.31, 1], accent [0.2, 0.24, 0.29, 1], texture brick.
Eave 11.0 m, total 24.6 m (documented size / photo proportion).

## Gaps

- Front assumed south (Central Ave); polygonal lobe is SW in outline, not clearly rear — orientation to verify; tower height estimated above Overture roof height.
- Footprint fits main block plus west polygonal lobe; held pending independent judge: front orientation assumed south, entrance pavilion/semicircular bay and clock-tower detail estimated from single photo, lunettes filled in per inventory.

## Same-agent self-review (2026-12-31, sculptor; independent judge owed)

Verdict **HELD**, mean 3.40 (massing/roof 3.5, openings/bays 3.0,
features 3.5, materials/color 3.5, footprint fit 3.5);
footprint_problem: none; status: held; publishable: false.
Largest discrepancy: Footprint fits main block plus west polygonal lobe; held pending independent judge: front orientation assumed south, entrance pavilion/semicircular bay and clock-tower detail estimated from single photo, lunettes filled in per inventory.
Regression/detail: openings kept regular per nomination bay counts; silhouette
features checked against text/photos (no invented spires/statues/signage).

## Stage-5 fix (2026-12-31, per independent JUDGE.md; held pending re-judge)

Clock tower moved to front (south) face and raised: walls to 21.2 m, cap 24.6 m, high clock faces, paired belfry arches above clock, stacked tower-front arches; corner turrets shrunk (r=1.0); hip-roof muddle removed (cross gables + roof deck).

Rebuilt `candidate.gltf` (= `rounds/stage-5.gltf`), re-rendered `render.png`
and visually verified against the judge's largest discrepancy / NPS cache
photos. No new scores claimed; status held, publishable false. NPS cache
only, no Overpass, no index/county files touched.

## Independent Re-Judge — 2026-12-31 stage-5 (not sculptor)

Judge viewed stage-5 `render.png` (candidate = rounds/stage-5.gltf verified),
README evidence, and NPS nomination photo/text from cache
`iowa-2026-12-31/nps-cache/` (cache-first, no fetch, no Overpass).
Pass bar: mean ≥3.5, no category <3, footprint fit ≥3.

- Scores: massing_roof 3.5, openings_bays 3.5, features 3.5, materials_color 3.5, footprint_fit 3.5
- Mean: 3.50
- Verdict: **PASS**; status: finished; publishable: true
- footprint_problem: none
- Held reason: none
- Largest discrepancy: Tall front clock tower with clock faces, belfry arches and pyramidal cap now dominates as in photo; remaining gap is simplified entrance pavilion/semicircular bay and roof intersections.
- Regression/detail: Arched windows/lunettes regular, turrets subordinated, brick/stone palette good. No invented statue/signage; tower fix is improvement, no regression.
- Review status: independent re-judge (judge was not sculptor)
