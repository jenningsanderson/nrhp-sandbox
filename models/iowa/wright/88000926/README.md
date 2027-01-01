---
nrhp_ref: '88000926'
name: Burlington, Cedar Rapids and Northern Railroad Passenger Station
state: iowa
county: Wright
city: Clarion
address: 302 S. Main
gers_id: b28838a8-235b-4676-b5b9-09948a3891ca
status: held
held_reason: "Independent re-judge stage-5: outline exceeds documented 88.5x26ft depot (platform likely); ticket bay/clerestory still weak under roof plane."
footprint_problem: too-big
lon: -93.73356646
lat: 42.72986864
eave_height_m: 3.9
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000926.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000926.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000926
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "Independent re-judge stage-5: outline exceeds documented 88.5x26ft depot (platform likely); ticket bay/clerestory still weak under roof plane."
  review_status: "independent re-judge (not sculptor), 2026-12-31 stage-5"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.73356646
  lat: 42.72986864
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000002fa93528f56e57c03f16478a6d5d4540ca6dfb1ef56e57c035eac6606a5d454020c95125ef6e57c0f3565d876a5d45405064f72eef6e57c0fd82ddb06d5d45402fa93528f56e57c03f16478a6d5d4540
  bbox: [-93.733713, 42.729809, -93.733346, 42.72991]
publishable: false
---

# 88000926 - Burlington, Cedar Rapids and Northern Railroad Passenger Station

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

- Section 7: 1898 Romanesque brick depot 26x88.5 ft, 18 ft at ridgeline, limestone water table (4 courses ashlar), limestone lintels/springstones at round arches, three large brick/stone chimneys (two 8 ft above roof, east chimney decorative with window through split flue), flat-fronted ticket-office bay 15'4" wide with rounded corners, dormer cap and clerestory, symmetrical window-door-window bays flanking bay, combination hip-and-gable roof with separate ridges over main building and west baggage room, north porch-like link with gable dormer, main block 55x26 ft east, baggage 19'7"x22'6" west. Photo: long low red-brick depot, central bay, big chimneys, hip/gable roof.

## Match decision

Top candidate b28838a8 point-in-footprint score 90, 320 m2; length/width exceed documented plan, documented dimensions modelled inside outline, anchor unverified. **footprint_problem: too-big** (vocab only). Anchor unverified.

## Stages

1. Massing: principal volumes/roof forms per evidence above, rooted in the
   Overture footprint frame (anchor = ring vertex-mean).
2. Openings/features: doors, windows, bays, tower/monitor/porch features.
3. Materials/refinement: bands/cornice/trim, palette below. Judged stage 3, HELD (JUDGE.md).
4. Judge gate (no geometry change). 5. Fix round per JUDGE.md largest discrepancy = candidate, held pending re-judge.

## Palette / heights

Wall [0.56, 0.34, 0.25, 1], roof [0.4, 0.34, 0.28, 1], accent [0.2, 0.25, 0.3, 1], texture brick.
Eave 3.9 m, total 5.5 m (documented size / photo proportion).

## Gaps

- Bay taken south (track side); chimney positions estimated from photo/plan; platform not modelled.
- Outline 30.0x11.2 m (320 m2) vs documented 88.5x26 ft (27.0x7.9 m) plus bay/porch; documented size modelled centred, outline likely includes platform. Held pending independent judge.

## Same-agent self-review (2026-12-31, sculptor; independent judge owed)

Verdict **HELD**, mean 3.30 (massing/roof 3.5, openings/bays 3.5,
features 3.5, materials/color 3.5, footprint fit 2.5);
footprint_problem: too-big; status: held; publishable: false.
Largest discrepancy: Outline 30.0x11.2 m (320 m2) vs documented 88.5x26 ft (27.0x7.9 m) plus bay/porch; documented size modelled centred, outline likely includes platform. Held pending independent judge.
Regression/detail: openings kept regular per nomination bay counts; silhouette
features checked against text/photos (no invented spires/statues/signage).

## Stage-5 fix (2026-12-31, per independent JUDGE.md; held pending re-judge)

Ticket bay protruded to v=-6.95 with wide clerestory band (2.7 m) and raised dormer cap (5.15 m); symmetrical window-door-window groups flanking bay centre; main roof overhang reduced 0.55->0.32 m; split-flue east window + flanking arches; chimneys widened. Outline still too-big (platform likely).

Rebuilt `candidate.gltf` (= `rounds/stage-5.gltf`), re-rendered `render.png`
and visually verified against the judge's largest discrepancy / NPS cache
photos. No new scores claimed; status held, publishable false. NPS cache
only, no Overpass, no index/county files touched.

## Independent Re-Judge — 2026-12-31 stage-5 (not sculptor)

Judge viewed stage-5 `render.png` (candidate = rounds/stage-5.gltf verified),
README evidence, and NPS nomination photo/text from cache
`iowa-2026-12-31/nps-cache/` (cache-first, no fetch, no Overpass).
Pass bar: mean ≥3.5, no category <3, footprint fit ≥3.

- Scores: massing_roof 3.5, openings_bays 3.0, features 3.0, materials_color 3.5, footprint_fit 2.5
- Mean: 3.10
- Verdict: **HELD**; status: held; publishable: false
- footprint_problem: too-big
- Held reason: Independent re-judge stage-5: outline exceeds documented 88.5x26ft depot (platform likely); ticket bay/clerestory still weak under roof plane.
- Largest discrepancy: Long brick hip/gable depot, water table and three chimneys read, but protruded ticket bay/dormer cap/clerestory and window-door-window rhythm remain barely legible vs photo.
- Regression/detail: Round arches regular, split-flue window present but not legible, dark infill triangulated. No invented signage/spire; reduced overhang helps, no regression.
- Review status: independent re-judge (judge was not sculptor)
