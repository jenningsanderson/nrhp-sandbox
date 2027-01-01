---
nrhp_ref: '83000360'
name: St. Patrick Church
state: iowa
county: Fremont
city: Imogene
address: 3rd St.
gers_id: 5218e1bc-1816-422c-9665-5b20c7be3fd5
status: held
held_reason: "independent re-judge stage-5 mean 3.10 below pass bar (mean>=3.5, none<3, fit>=3); Tower raised/narrowed with enlarged battlements and paired belfry lancets, dark tile roof now contrasts the br... see Re-judge section"
lon: -95.42597482
lat: 40.88072520
eave_height_m: 9.0
total_height_m: 23.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000360
  nomination_digitized: true
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-small
  held_reason: "independent re-judge stage-5 mean 3.10 below pass bar (mean>=3.5, none<3, fit>=3); Tower raised/narrowed with enlarged battlements and paired belfry lancets, dark tile roof now contrasts the br... see Re-judge section"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.42597482
  lat: 40.88072520
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000500000072fc506944db57c0cd0b0b49c1704440847e4ba544db57c0cda66d0db670444020d9b7ee41db57c08bb7dfebb570444044f751b241db57c08b1c7d27c170444072fc506944db57c0cd0b0b49c1704440
  bbox:
  - -95.42607879638672
  - 40.880550384521484
  - -95.42587280273438
  - 40.88090515136719
publishable: false
---

# 83000360 - St. Patrick Church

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

1915-19 (dedicated 1919) Gothic/Romanesque Revival, Black Hylex St. Louis pressed brick with stone trim, rectangular plan stated 150x65 ft, square corner bell tower projecting on SE corner flush with main (south) facade, stone water table/bands continuing cornice line around tower and window archivolts, wall buttresses with stone caps, battlemented tower, domed corner buttress, front projecting multi-gabled pavilion, large front window with quoined stone surround, pointed-arch doors/windows, trefoil lancets, leaded blue glass fanlights over three doors, raised foundation, small projecting side confessionals, one-story vestry additions in rear surrounding transept, very broad steeply gabled tile roof. Photo: south front gable + tall SE tower right, lancet side windows, buttresses.

## Match decision / footprintProblem

Matched GERS score 108.5 dist 0.0 m, named Saint Patrick Catholic Church, OSM rectangle 532.2 m2, 38.3x14.9 m N-S. footprintProblem too-small: nomination plan 150x65 ft (45.7x19.8 m) exceeds outline even allowing tower/vestry; modelled footprint-locked nave+tower+rear vestry inside outline, anchor unverified.

Footprint: Overture (overture-iowa-w123.json) GERS `5218e1bc-1816-422c-9665-5b20c7be3fd5` v1.
Anchor is the footprint ring vertex-mean (-95.42597482, 40.88072520),
embedded in `sculpt.py` as FOOTPRINTS + WKB.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: regular strip-built doors/windows at nomination bay counts (no bowtie/X).
3. Materials/refinement: bands, water table/cornice, foundation, sign/date ticks. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.4, 0.22, 0.17, 1], roof [0.48, 0.26, 0.2, 1], accent [0.3, 0.42, 0.58, 1], texture brick.
Eave 9.0 m, total 20.5 m (nomination dimensions where given, else photo proportion).

## Gaps

- Independent judge not yet run; quality scores deliberately absent, not fabricated.
- Anchor unverified; footprint verdict `too-small` as above.

## Independent judge (Iowa W3-2, 2026-12-31)

Independent judge (did not sculpt) scored massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 2.5, footprint fit 2.5; mean 2.80, verdict **HELD**, status `held`, publishable false, footprint_problem `too-small`, review_status independent. Largest discrepancy: Nave, SE tower, buttresses, pavilion and vestry are recognisable, but tower is too short/wide with token battlements vs the tall battlemented tower in photos, roof and walls are the same saturated red (tile roof should contrast dark), front gable large window/three pointed doors are at the render edge and distorted, side lancets are sparse/small. Outline 38.3x14.9 m is well under nomination 150x65 ft (45.7x19.8 m). Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31, HELD pending independent re-judge)

Tower raised/narrowed to 21.6 m with enlarged battlements (S/E/W) and paired belfry lancets, dark tile roof contrasting pressed brick, front window/quoined surround and three-door pavilion enlarged, side lancets enlarged/regular single-pane. Candidate == rounds/stage-5.gltf. Footprint too-small vs nomination 150x65 ft unchanged — redraw still owed. Status remains **held**; stage-4 judge scores above are unchanged and no new score is claimed. Re-judge required.

## Re-judge (Iowa W3-2 stage-5, 2026-12-31)

Independent re-judge (judge agent dddd8359-ce00-42eb-b592-be914894b035; did not sculpt, no sculpt/JUDGE/index edits) scored stage-5 candidate (candidate.gltf == rounds/stage-5.gltf, hash verified) against nomination Text/Photos from the iowa nps-cache (cache-first, no NPS fetch), standard render.png plus custom azimuth renders where the standard view hid the front (01001542, 08001043). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.0, footprint fit 2.5; mean 3.10. Verdict **HELD**, status `held`, publishable false, footprint_problem `too-small`, review_status independent. Ship everything with quality noted; iterate up to 10 rounds while improving.

Largest discrepancy: Tower raised/narrowed with enlarged battlements and paired belfry lancets, dark tile roof now contrasts the brick, front window/quoined surround and three-door pavilion enlarged, side lancets larger and regular. Still held: brick remains saturated red vs black pressed brick in the nomination, front pavilion detail crowds the render edge, and the 38.3x14.9 m outline is still well under the nomination 150x65 ft (45.7x19.8 m) plan. Candidate == rounds/stage-5.gltf (hash verified).

Regression + detail pass: stage-5 compared with stage-3 judge findings — every stage-4 fix was attempted and none regressed massing/opening regularity beyond the bowtie/X glazing noted above (render triangulation alone not penalised); silhouette details (tower/battlements/dormers/porch/marquee/parapet as applicable) checked against nomination text/photos; no complexity added without evidence found.

Next fixes: Redraw footprint toward nomination plan; darken brick toward black pressed brick while keeping stone trim contrast.
