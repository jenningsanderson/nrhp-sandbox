---
nrhp_ref: '77000569'
name: Eagle Grove Public Library
state: iowa
county: Wright
city: Eagle Grove
address: 401 W. Broadway
gers_id: da4fc35a-54f8-4884-a6cf-044de7eb657e
status: held
held_reason: "Independent re-judge stage-5: index outline oversized complex, likely wrong building (Historical Society candidate east); rematch owed before publishable."
footprint_problem: wrong-building
lon: -93.90701795
lat: 42.66444281
eave_height_m: 6.3
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000569.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000569.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000569
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 1.5}
  footprint_problem: wrong-building
  held_reason: "Independent re-judge stage-5: index outline oversized complex, likely wrong building (Historical Society candidate east); rematch owed before publishable."
  review_status: "independent re-judge (not sculptor), 2026-12-31 stage-5"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.90701795
  lat: 42.66444281
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000130000002a858abb0b7a57c08884effd0d554540965b5a0d097a57c0bd3b8d0f0e554540aeb4311b097a57c0aff1f4a512554540f262bc410f7a57c03246da7c12554540da09e5330f7a57c0e18739f70d554540c98a86310e7a57c08884effd0d554540768c2b2e0e7a57c0a0843efd0c554540820cd3ad0d7a57c0f38299000d554540404b57b00d7a57c0c91759d70d5545402f281df60c7a57c0469561dc0d554540882b67ef0c7a57c0be2d58aa0b5545409f33b3e00f7a57c0ca3736960b55454033dc80cf0f7a57c0d9113ddf055545401243bcbf0b7a57c0740415fa05554540fa00eec30b7a57c085df974407554540190c642c097a57c0bb963556075545404fc3013e097a57c01d3059260d554540a1e69ab80b7a57c011f868160d5545402a858abb0b7a57c08884effd0d554540
  bbox: [-93.907219, 42.664242, -93.906802, 42.664632]
publishable: false
---

# 77000569 - Eagle Grove Public Library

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

- Nomination: 1903 Carnegie, Smith & Gage, Beaux-Arts; round conical-roofed entrance pavilion at corner flanked at right angles by two 31-ft wings, curved bookstack area rear; 3 bays south, 4 east incl. rusticated sandstone basement entrance; dressed-stone raised basement, brick common bond, high diamond-paned windows with stone jack-arch lintels/sills, corner pilasters, full entablature with parapet, doorway flanked by four engaged Ionic columns, terracotta Carnegie medallion above, curved steps. Photo: red-brick corner pavilion with conical roof, parapeted wings, tall windows.

## Match decision

Assumptive candidate da4fc35a score 19.1 dist 20.9 m, 1180.8 m2 — rejected as the historic plan on size/shape; modelled documented form centred on its anchor, held wrong-building, rematch to d2dae5a1 (Historical Society) owed by coordinator. **footprint_problem: wrong-building** (vocab only). Anchor unverified.

## Stages

1. Massing: principal volumes/roof forms per evidence above, rooted in the
   Overture footprint frame (anchor = ring vertex-mean).
2. Openings/features: doors, windows, bays, tower/monitor/porch features.
3. Materials/refinement: bands/cornice/trim, palette below. Judged stage 3, HELD (JUDGE.md).
4. Judge gate (no geometry change). 5. Fix round per JUDGE.md largest discrepancy = candidate, held pending re-judge.

## Palette / heights

Wall [0.58, 0.36, 0.27, 1], roof [0.34, 0.32, 0.3, 1], accent [0.2, 0.26, 0.32, 1], texture brick.
Eave 6.3 m, total 9.0 m (documented size / photo proportion).

## Gaps

- Siting/orientation unverified until rematch; pavilion placed SE corner per south/east bay counts; curved rear stacks approximated.
- Index outline is a 34x43 m, 1180 m2 complex 20.9 m from the NRHP point, far larger than the 1903 Carnegie (31-ft wings, round entrance pavilion); candidate d2dae5a1 named Eagle Grove Historical Society (the museum use in the nomination) 42 m east is likely the historic building. Historic form modelled centred on anchor pending rematch.

## Same-agent self-review (2026-12-31, sculptor; independent judge owed)

Verdict **HELD**, mean 3.10 (massing/roof 3.5, openings/bays 3.5,
features 3.5, materials/color 3.5, footprint fit 1.5);
footprint_problem: wrong-building; status: held; publishable: false.
Largest discrepancy: Index outline is a 34x43 m, 1180 m2 complex 20.9 m from the NRHP point, far larger than the 1903 Carnegie (31-ft wings, round entrance pavilion); candidate d2dae5a1 named Eagle Grove Historical Society (the museum use in the nomination) 42 m east is likely the historic building. Historic form modelled centred on anchor pending rematch.
Regression/detail: openings kept regular per nomination bay counts; silhouette
features checked against text/photos (no invented spires/statues/signage).

## Stage-5 fix (2026-12-31, per independent JUDGE.md; held pending re-judge)

Hip wing roofs and giant rear cone/disc removed: flat roofs behind parapet/entablature, curved bookstacks flat-capped and shrunk (r=3.9); pavilion cone lowered/narrowed; Ionic columns r=0.23, larger Carnegie medallion, corner pilasters. Still wrong-building footprint — rematch to Historical Society candidate owed by coordinator, not done here.

Rebuilt `candidate.gltf` (= `rounds/stage-5.gltf`), re-rendered `render.png`
and visually verified against the judge's largest discrepancy / NPS cache
photos. No new scores claimed; status held, publishable false. NPS cache
only, no Overpass, no index/county files touched.

## Independent Re-Judge — 2026-12-31 stage-5 (not sculptor)

Judge viewed stage-5 `render.png` (candidate = rounds/stage-5.gltf verified),
README evidence, and NPS nomination photo/text from cache
`iowa-2026-12-31/nps-cache/` (cache-first, no fetch, no Overpass).
Pass bar: mean ≥3.5, no category <3, footprint fit ≥3.

- Scores: massing_roof 3.0, openings_bays 3.5, features 3.0, materials_color 3.5, footprint_fit 1.5
- Mean: 2.90
- Verdict: **HELD**; status: held; publishable: false
- footprint_problem: wrong-building
- Held reason: Independent re-judge stage-5: index outline oversized complex, likely wrong building (Historical Society candidate east); rematch owed before publishable.
- Largest discrepancy: Parapeted flat wings and conical pavilion now correct silhouette, but wings/rear curved-stack disc remain oversized vs 31-ft wings and model sits on wrong-building footprint.
- Regression/detail: Tall windows/basement/Ionic columns/medallion improved; rear flat disc still unsupported prominence. No statue/spire invention; hip-roof regression removed.
- Review status: independent re-judge (judge was not sculptor)
