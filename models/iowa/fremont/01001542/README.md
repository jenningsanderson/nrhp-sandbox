---
nrhp_ref: '01001542'
name: Rector, Jason and Elizabeth Baylor, House
state: iowa
county: Fremont
city: Thurman
address: 2174 Bluff Rd.
gers_id: e4b2c636-aedf-4ec5-87cc-315b13d2f15f
status: held
held_reason: "independent re-judge stage-5 mean 2.80 below pass bar (mean>=3.5, none<3, fit>=3); Stage-5 fixes land: front roof pitch lowered, rear T wing separated/lowered, projecting entablature, enlarged ... see Re-judge section"
lon: -95.70997775
lat: 40.73266225
eave_height_m: 6.6
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001542.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001542.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001542
  nomination_digitized: true
quality:
  verdict: HELD
  score: 2.80
  mean: 2.80
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: wrong-shape
  held_reason: "independent re-judge stage-5 mean 2.80 below pass bar (mean>=3.5, none<3, fit>=3); Stage-5 fixes land: front roof pitch lowered, rear T wing separated/lowered, projecting entablature, enlarged ... see Re-judge section"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.70997775
  lat: 40.73266225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000680586ac6eed57c01172deffc75d4440d844662e70ed57c0dac87553ca5d44402b6b9be271ed57c08e93c2bcc75d4440d26d895c70ed57c095b88e71c55d4440680586ac6eed57c01172deffc75d4440
  bbox:
  - -95.71009063720703
  - 40.732582092285156
  - -95.70987701416016
  - 40.73273849487305
publishable: false
---

# 01001542 - Rector, Jason and Elizabeth Baylor, House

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

1859 two-story Greek Revival soft-brick (three-wyth) house; low-pitched gable roofs, wide wood entablature band at cornice, Roman-Tuscan Doric columns support one-story entry porch, four-panel front door with rectangular sidelights and row of transom lights, six-paned windows with wooden lintels, first-floor windows taller than upper; two gable-roofed wings joined in T-shape, enclosed porch NW of kitchen, one-story pantry/summer-kitchen wing SE, upper front door onto former full-width porch (now small balcony over entry porch in photo), three chimneys at three exterior wing ends. Photo: SW front 4 bays, door centre-right, balcony rail above entry porch.

## Match decision / footprintProblem

Assumptive match (score 23.4, NRHP point 16.6 m): ML diamond/square 135.8 m2 rotated 45 deg, side ~11.7 m, SW edge = front facade, axis consistent with SW-front/NE-rear T plan at isolated farm site; identity accepted provisionally, anchor unverified. footprintProblem wrong-shape: square outline merges T wings, enclosed NW porch and one-story SE wing into one block; modelled as T + lower side wings inside outline.

Footprint: Overture (overture-iowa-w123.json) GERS `e4b2c636-aedf-4ec5-87cc-315b13d2f15f` v4.
Anchor is the footprint ring vertex-mean (-95.70997775, 40.73266225),
embedded in `sculpt.py` as FOOTPRINTS + WKB.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: regular strip-built doors/windows at nomination bay counts (no bowtie/X).
3. Materials/refinement: bands, water table/cornice, foundation, sign/date ticks. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.58, 0.34, 0.26, 1], roof [0.3, 0.27, 0.25, 1], accent [0.2, 0.28, 0.36, 1], texture brick.
Eave 6.6 m, total 8.7 m (nomination dimensions where given, else photo proportion).

## Gaps

- Independent judge not yet run; quality scores deliberately absent, not fabricated.
- Anchor unverified; footprint verdict `wrong-shape` as above.

## Independent judge (Iowa W3-2, 2026-12-31)

Independent judge (did not sculpt) scored massing/roof 2.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.0; mean 2.60, verdict **HELD**, status `held`, publishable false, footprint_problem `wrong-shape`, review_status independent. Largest discrepancy: Front (seen in opposite-angle render) has regular tall sash, entry porch and balcony, but the T wings read as one oversize steep-roofed block behind/above the low-pitched Greek Revival front; wide entablature is a thin cream strip, porch columns/balcony rail are token, and the square ML outline merges T wings, enclosed NW porch and SE one-storey wing. Candidate hash differs from rounds/stage-3 despite README claiming exact stage-3 build. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31, HELD pending independent re-judge)

Lowered front roof to low pitch (total 8.7→7.9 m), rear T wing lowered/separated (eave 6.2/ridge 7.3 m), entablature widened/projecting, Doric porch columns enlarged (r 0.23) with capitals and full balcony rails, single-pane sash. Candidate reconciled: candidate.gltf == rounds/stage-5.gltf. Footprint wrong-shape/anchor unverified unchanged — rematch still owed. Status remains **held**; stage-4 judge scores above are unchanged and no new score is claimed. Re-judge required.

## Re-judge (Iowa W3-2 stage-5, 2026-12-31)

Independent re-judge (judge agent dddd8359-ce00-42eb-b592-be914894b035; did not sculpt, no sculpt/JUDGE/index edits) scored stage-5 candidate (candidate.gltf == rounds/stage-5.gltf, hash verified) against nomination Text/Photos from the iowa nps-cache (cache-first, no NPS fetch), standard render.png plus custom azimuth renders where the standard view hid the front (01001542, 08001043). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.0; mean 2.80. Verdict **HELD**, status `held`, publishable false, footprint_problem `wrong-shape`, review_status independent. Ship everything with quality noted; iterate up to 10 rounds while improving.

Largest discrepancy: Stage-5 fixes land: front roof pitch lowered, rear T wing separated/lowered, projecting entablature, enlarged Doric porch columns with capitals and full balcony rails all read (front verified in custom azimuth render; standard render hides it at the edge). Still held: the dark T-wing roofs remain an oversize block over the low Greek Revival front with a red gable triangle, and the square ML outline still merges T wings, enclosed NW porch and SE one-storey wing (assumptive match, anchor unverified). Candidate == rounds/stage-5.gltf (hash verified), reconciling the stage-3 mismatch.

Regression + detail pass: stage-5 compared with stage-3 judge findings — every stage-4 fix was attempted and none regressed massing/opening regularity beyond the bowtie/X glazing noted above (render triangulation alone not penalised); silhouette details (tower/battlements/dormers/porch/marquee/parapet as applicable) checked against nomination text/photos; no complexity added without evidence found.

Next fixes: Rematch/redraw footprint to the T plan and verify anchor; shrink/soften rear wing roof mass and remove red gable infill.
