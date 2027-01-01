---
nrhp_ref: '81000238'
name: Fremont County Courthouse
state: iowa
county: Fremont
city: Sidney
address: Clay St.
gers_id: b4a7e972-4965-47fc-bd56-2bd0fcd99d3d
status: held
held_reason: "independent re-judge stage-5 mean 3.00 below pass bar (mean>=3.5, none<3, fit>=3); Tower now tall and narrow, rising well above the hipped roof; arched entrance porch on squat granite columns w... see Re-judge section"
lon: -95.64370500
lat: 40.74580533
eave_height_m: 8.4
total_height_m: 18.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000238.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000238.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000238
  nomination_digitized: true
quality:
  verdict: HELD
  score: 3.00
  mean: 3.00
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: wrong-shape
  held_reason: "independent re-judge stage-5 mean 3.00 below pass bar (mean>=3.5, none<3, fit>=3); Tower now tall and narrow, rising well above the hipped roof; arched entrance porch on squat granite columns w... see Re-judge section"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.64370500
  lat: 40.74580533
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000000ababda431e957c05da8fc6b795f444015e63dce34e957c05da8fc6b795f444015e63dce34e957c0425f7afb735f44400bd462f030e957c0425f7afb735f44400bd462f030e957c06abe4a3e765f44400ababda431e957c06abe4a3e765f44400ababda431e957c05da8fc6b795f4440
  bbox:
  - -95.64385986328125
  - 40.745723724365234
  - -95.64360046386719
  - 40.74589920043945
publishable: false
---

# 81000238 - Fremont County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures; wall colour via
baseColorFactor only. County index/county README not edited by the sculptor;
coordinator folds status in. Status: **HELD** pending independent judge
(no scores fabricated). Nomination Text+Photos PDFs digitized, fetched
paced cache-first into iowa nps-cache (no 429), Section 7 read, photos viewed.

## Evidence (nomination Section 7 read; photos viewed)

1889 brick courthouse, Clay St. between Illinois and Indiana, courthouse square; rather plain for period, chief features entrance porch with round arches on squat medieval-looking granite columns and brick wall dormers with triangular pediments and oculus windows; numerals 1889 over arch above main entry, cement steps between short granite columns; stucco once covered (alteration note), rear entrance widened, aluminum windows/doors later. Photo: two stories on raised basement, squat central entrance tower west of centre with hipped cap and shed dormers, hipped main roof, stone bands.

## Match decision / footprintProblem

Matched GERS score 38.2 dist 1.8 m, 328.4 m2 L-outline (19.9x18.4 m, NE notch) height 4.18 m in Overture (too low for 2-storey+tower); outline treated as clipped/merged plan, tower modelled within south front. footprintProblem wrong-shape: L notch and straightened walls contradict rectangular courthouse+tower massing in photo; anchor unverified.

Footprint: Overture (overture-iowa-w123.json) GERS `b4a7e972-4965-47fc-bd56-2bd0fcd99d3d` v4.
Anchor is the footprint ring vertex-mean (-95.64370500, 40.74580533),
embedded in `sculpt.py` as FOOTPRINTS + WKB.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: regular strip-built doors/windows at nomination bay counts (no bowtie/X).
3. Materials/refinement: bands, water table/cornice, foundation, sign/date ticks. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.52, 0.3, 0.22, 1], roof [0.32, 0.3, 0.3, 1], accent [0.2, 0.26, 0.34, 1], texture brick.
Eave 8.4 m, total 15.5 m (nomination dimensions where given, else photo proportion).

## Gaps

- Independent judge not yet run; quality scores deliberately absent, not fabricated.
- Anchor unverified; footprint verdict `wrong-shape` as above.

## Independent judge (Iowa W3-2, 2026-12-31)

Independent judge (did not sculpt) scored massing/roof 2.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.5; mean 2.70, verdict **HELD**, status `held`, publishable false, footprint_problem `wrong-shape`, review_status independent. Largest discrepancy: Entrance tower is squat with a broad pyramidal cap, where photos show a tall narrow tower rising well above the hipped roof; entrance porch is a flat token canopy, not round arches on squat granite columns, and pedimented wall dormers/oculi are tiny ticks. Regular tall sash and stone bands do read. L-shaped clipped outline contradicts rectangular courthouse+tower plan. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31, HELD pending independent re-judge)

Entrance tower raised/narrowed (15.6 m shaft, 18.2 m cap) well above hipped roof, arched porch rebuilt on squat granite columns (r 0.30) with cornice/steps, pedimented dormers and oculi enlarged, brick desaturated. Candidate == rounds/stage-5.gltf. Footprint wrong-shape unchanged — redraw/verify still owed. Status remains **held**; stage-4 judge scores above are unchanged and no new score is claimed. Re-judge required.

## Re-judge (Iowa W3-2 stage-5, 2026-12-31)

Independent re-judge (judge agent dddd8359-ce00-42eb-b592-be914894b035; did not sculpt, no sculpt/JUDGE/index edits) scored stage-5 candidate (candidate.gltf == rounds/stage-5.gltf, hash verified) against nomination Text/Photos from the iowa nps-cache (cache-first, no NPS fetch), standard render.png plus custom azimuth renders where the standard view hid the front (01001542, 08001043). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.5; mean 3.00. Verdict **HELD**, status `held`, publishable false, footprint_problem `wrong-shape`, review_status independent. Ship everything with quality noted; iterate up to 10 rounds while improving.

Largest discrepancy: Tower now tall and narrow, rising well above the hipped roof; arched entrance porch on squat granite columns with steps, pedimented dormers with oculi, regular tall sash and stone bands read; brick desaturated. Still held: tower cap is a plain pyramid vs the photo's hipped, dormered cap, dormers/oculi remain small, and the L-shaped clipped outline still contradicts the rectangular courthouse-plus-tower plan. Candidate == rounds/stage-5.gltf (hash verified).

Regression + detail pass: stage-5 compared with stage-3 judge findings — every stage-4 fix was attempted and none regressed massing/opening regularity beyond the bowtie/X glazing noted above (render triangulation alone not penalised); silhouette details (tower/battlements/dormers/porch/marquee/parapet as applicable) checked against nomination text/photos; no complexity added without evidence found.

Next fixes: Redraw/verify footprint to rectangular plan; model tower cap dormers and enlarge wall dormers/oculi.
