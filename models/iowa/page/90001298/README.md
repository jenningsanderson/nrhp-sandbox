---
nrhp_ref: '90001298'
name: Wabash Combination Depot--Shenandoah
state: iowa
county: Page
city: Shenandoah
address: Jct. Ferguson Rd. and Burlington Northern Tracks
gers_id: 9569a333-6a82-4b66-9eb6-c99cfd35b4b5
status: held
held_reason: "Independent re-judge stage-5: outline 31.2x11.2m vs documented 88x20ft depot, platform likely included; cross-gable bay/sign/braces still weak in render."
footprint_problem: too-big
lon: -95.37067471
lat: 40.77221843
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001298.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001298.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001298
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "Independent re-judge stage-5: outline 31.2x11.2m vs documented 88x20ft depot, platform likely included; cross-gable bay/sign/braces still weak in render."
  review_status: "independent re-judge (not sculptor), 2026-12-31 stage-5"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.37067471
  lat: 40.77221843
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000070000000ce6af90b9d757c0ff092e56d4624440cd785be9b5d757c01edc9db5db624440b4024356b7d757c0008fa850dd624440b9718bf9b9d757c02635b401d8624440f4893c49bad757c01a87fa5dd86244402f88484dbbd757c0d40e7f4dd66244400ce6af90b9d757c0ff092e56d4624440
  bbox: [-95.370807, 40.772105, -95.370478, 40.772379]
publishable: false
---

# 90001298 - Wabash Combination Depot--Shenandoah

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

- Section 7: 1903 one-story frame combination depot, 88 ft wide x 20 ft deep, 6x2 bays, island depot; Stick/Queen Anne mixed siding (board-and-batten main band, drop siding above windows, shingled gable panels with station sign and Queen Anne peak window), gabled roof wide overhanging eaves on spindled braces, rolled asphalt, two brick chimneys on rear slope; cross-gabled bays front (angled, 14'3" x 3') and rear (rectangular, 2'), 2/2 sash, waiting-room doors flanking front bay, freight room long north end, moved to Sportsman's Park. Photos: boarded openings, long low gabled block, central cross-gable bay.

## Match decision

Top candidate 9569a333 point-in-footprint score 90, 304 m2, long axis NE-SW (u at 53 deg). Outline wider/longer than documented building, so documented dimensions modelled inside it. **footprint_problem: too-big** (vocab only). Anchor unverified.

## Stages

1. Massing: principal volumes/roof forms per evidence above, rooted in the
   Overture footprint frame (anchor = ring vertex-mean).
2. Openings/features: doors, windows, bays, tower/monitor/porch features.
3. Materials/refinement: bands/cornice/trim, palette below. Judged stage 3, HELD (JUDGE.md).
4. Judge gate (no geometry change). 5. Fix round per JUDGE.md largest discrepancy = candidate, held pending re-judge.

## Palette / heights

Wall [0.74, 0.63, 0.47, 1], roof [0.3, 0.28, 0.27, 1], accent [0.42, 0.27, 0.2, 1], texture clapboard.
Eave 3.6 m, total 7.0 m (documented size / photo proportion).

## Gaps

- Front (trackside) taken as SE long side (v negative); exact bay position along length estimated from plan description; boarded photo openings modelled as original fenestration.
- Footprint is 31.2x11.2 m in depot frame (304 m2) vs documented 88x20 ft (26.8x6.1 m) building; outline likely includes platform/bays. Documented size modelled centred in outline, anchor unverified.

## Same-agent self-review (2026-12-31, sculptor; independent judge owed)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.5,
features 3.5, materials/color 3.0, footprint fit 2.5);
footprint_problem: too-big; status: held; publishable: false.
Largest discrepancy: Footprint is 31.2x11.2 m in depot frame (304 m2) vs documented 88x20 ft (26.8x6.1 m) building; outline likely includes platform/bays. Documented size modelled centred in outline, anchor unverified.
Regression/detail: openings kept regular per nomination bay counts; silhouette
features checked against text/photos (no invented spires/statues/signage).

## Stage-5 fix (2026-12-31, per independent JUDGE.md; held pending re-judge)

Roof steepened (ridge 6.85 m) with shingled (roof-material) gable panels and blank station-sign boards; front bay rebuilt angled (14'3") with taller cross gable (6.45 m); spindled braces 22/side; brick rear-slope chimneys (accent, w=0.85); Stick siding contrast band + darker wall palette; freight door reduced, tall regular 2/2 sash. Outline still too-big (platform likely).

Rebuilt `candidate.gltf` (= `rounds/stage-5.gltf`), re-rendered `render.png`
and visually verified against the judge's largest discrepancy / NPS cache
photos. No new scores claimed; status held, publishable false. NPS cache
only, no Overpass, no index/county files touched.

## Independent Re-Judge — 2026-12-31 stage-5 (not sculptor)

Judge viewed stage-5 `render.png` (candidate = rounds/stage-5.gltf verified),
README evidence, and NPS nomination photo/text from cache
`iowa-2026-12-31/nps-cache/` (cache-first, no fetch, no Overpass).
Pass bar: mean ≥3.5, no category <3, footprint fit ≥3.

- Scores: massing_roof 3.5, openings_bays 3.0, features 3.0, materials_color 3.0, footprint_fit 2.5
- Mean: 3.00
- Verdict: **HELD**; status: held; publishable: false
- footprint_problem: too-big
- Held reason: Independent re-judge stage-5: outline 31.2x11.2m vs documented 88x20ft depot, platform likely included; cross-gable bay/sign/braces still weak in render.
- Largest discrepancy: Steeper roof and brick chimneys improved, but angled front bay/cross-gable remains low/small vs photo and shingled gable sign boards/spindled braces are not legible.
- Regression/detail: Tall sash regular, freight door reduced; siding contrast still washed and openings sparse. No invented signage text/statue. No regression; identity features under-scaled.
- Review status: independent re-judge (judge was not sculptor)
