---
nrhp_ref: '83000359'
name: Hamburg Public Library
state: iowa
county: Fremont
city: Hamburg
address: 1301 Main St.
gers_id: a713ca13-64d0-4739-9915-7beba2609d97
status: held
held_reason: "independent re-judge stage-5 mean 3.40 below pass bar (mean>=3.5, none<3, fit>=3); Largest stage-3 defect fixed: no visible pitched roof — hollow parapet ring with raised centre bay, recessed f... see Re-judge section"
lon: -95.65741655
lat: 40.60630242
eave_height_m: 5.8
total_height_m: 6.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000359
  nomination_digitized: true
quality:
  verdict: HELD
  score: 3.40
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: "independent re-judge stage-5 mean 3.40 below pass bar (mean>=3.5, none<3, fit>=3); Largest stage-3 defect fixed: no visible pitched roof — hollow parapet ring with raised centre bay, recessed f... see Re-judge section"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.65741655
  lat: 40.60630242
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000005cdf2cca11ea57c08664b7859d4d4440a9177c9a13ea57c008cd09359e4d4440552d8e6f14ea57c0f9179c1c994d444008f53e9f12ea57c00b6f206e984d44405cdf2cca11ea57c08664b7859d4d4440
  bbox:
  - -95.65750885009766
  - 40.6062126159668
  - -95.65733337402344
  - 40.60639190673828
publishable: false
---

# 83000359 - Hamburg Public Library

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

1915-20 (est.) brick with wood trim, Georgian Revival small library, excellently preserved; five-bay facade nicely proportioned, no central pavilion (slight raising of parapet over centre bay), visual base from slight projection of basement and several soldier courses at water-table level, plan Type I. Photo (SE corner): one tall story on raised basement, dark brick, broad white entablature/cornice and parapet, tall round-arched windows with keystones, centre entry with pedimented surround and steps, three arched windows on side.

## Match decision / footprintProblem

Matched GERS score 39.9 dist 0.1 m, OSM rectangle 171.8 m2, 17.7x9.6 m rotated (long axis NE, facade SE to Main St.), height 10 m in Overture disregarded vs photo 1 tall storey+basement. footprintProblem none: rectangle fits five-bay block; anchor unverified.

Footprint: Overture (overture-iowa-w123.json) GERS `a713ca13-64d0-4739-9915-7beba2609d97` v2.
Anchor is the footprint ring vertex-mean (-95.65741655, 40.60630242),
embedded in `sculpt.py` as FOOTPRINTS + WKB.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: regular strip-built doors/windows at nomination bay counts (no bowtie/X).
3. Materials/refinement: bands, water table/cornice, foundation, sign/date ticks. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.42, 0.24, 0.18, 1], roof [0.3, 0.28, 0.27, 1], accent [0.62, 0.7, 0.74, 1], texture brick.
Eave 5.8 m, total 6.6 m (nomination dimensions where given, else photo proportion).

## Gaps

- Independent judge not yet run; quality scores deliberately absent, not fabricated.
- Anchor unverified; footprint verdict `none` as above.

## Independent judge (Iowa W3-2, 2026-12-31)

Independent judge (did not sculpt) scored massing/roof 2.5, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 3.5; mean 2.90, verdict **HELD**, status `held`, publishable false, footprint_problem `none`, review_status independent. Largest discrepancy: A large exposed hip/gable roof dominates, where the photo shows a flat parapet with broad white entablature/cornice and roof hidden behind it; five-bay front and three side arches are present but glazing renders as bowtie/X distortions, centre entry surround is token columns rather than pedimented surround, brick is too light/red vs dark brick in photo. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31, HELD pending independent re-judge)

No visible pitched roof: hollow parapet ring raised with raised centre bay, recessed flat roof behind broad white entablature/coping, arched windows single-pane flush glazing, pedimented entry surround/columns enlarged, brick darkened. Candidate == rounds/stage-5.gltf. Status remains **held**; stage-4 judge scores above are unchanged and no new score is claimed. Re-judge required.

## Re-judge (Iowa W3-2 stage-5, 2026-12-31)

Independent re-judge (judge agent dddd8359-ce00-42eb-b592-be914894b035; did not sculpt, no sculpt/JUDGE/index edits) scored stage-5 candidate (candidate.gltf == rounds/stage-5.gltf, hash verified) against nomination Text/Photos from the iowa nps-cache (cache-first, no NPS fetch), standard render.png plus custom azimuth renders where the standard view hid the front (01001542, 08001043). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 3.5; mean 3.40. Verdict **HELD**, status `held`, publishable false, footprint_problem `none`, review_status independent. Ship everything with quality noted; iterate up to 10 rounds while improving.

Largest discrepancy: Largest stage-3 defect fixed: no visible pitched roof — hollow parapet ring with raised centre bay, recessed flat roof behind broad white entablature/coping, pedimented entry surround with columns and steps, dark brick, five-bay front and three side arches. Closest to the bar but still held: arched-window glazing still renders as pale bowtie/X distortions rather than regular flush sash with keystones, and the recessed roof plane reads large/flat from above. Footprint fit unchanged at 3.5 (none). Candidate == rounds/stage-5.gltf (hash verified).

Regression + detail pass: stage-5 compared with stage-3 judge findings — every stage-4 fix was attempted and none regressed massing/opening regularity beyond the bowtie/X glazing noted above (render triangulation alone not penalised); silhouette details (tower/battlements/dormers/porch/marquee/parapet as applicable) checked against nomination text/photos; no complexity added without evidence found.

Next fixes: Rebuild arched glazing as regular single-pane flush rectangles with keystones; that alone could clear the bar next round.
