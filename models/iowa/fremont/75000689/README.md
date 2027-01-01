---
nrhp_ref: '75000689'
name: Todd House
state: iowa
county: Fremont
city: Tabor
address: Park St.
gers_id: 987a8bf9-d154-4ce6-9f6c-f5dce79cd95a
status: held
held_reason: "independent re-judge stage-5 mean 2.80 below pass bar (mean>=3.5, none<3, fit>=3); Single shallow full-width shed porch roof with openwork posts/frieze replaces the four gablets, ridge lowered,... see Re-judge section"
lon: -95.67661186
lat: 40.89954179
eave_height_m: 5.2
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000689.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000689.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000689
  nomination_digitized: true
quality:
  verdict: HELD
  score: 2.80
  mean: 2.80
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 3.0, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "independent re-judge stage-5 mean 2.80 below pass bar (mean>=3.5, none<3, fit>=3); Single shallow full-width shed porch roof with openwork posts/frieze replaces the four gablets, ridge lowered,... see Re-judge section"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.67661186
  lat: 40.89954179
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000f000000baba63b14deb57c04e0e9f7422734440d2fc31ad4deb57c03dd7f7e1207344400f971c774aeb57c0ddcebef220734440e012807f4aeb57c04dda54dd237344404a61dee34ceb57c0ace28dcc237344401add41ec4ceb57c02e5915e1267344408b36c7b94deb57c02e5915e1267344408b36c7b94deb57c0289cdd5a2673444013d21a834eeb57c058207a522673444013d21a834eeb57c07c2aa73d25734440e333d93f4feb57c0abae433525734440fb75a73b4feb57c06bf3ffaa23734440f5b86fb54eeb57c06bf3ffaa23734440f5b86fb54eeb57c07d923b6c22734440baba63b14deb57c04e0e9f7422734440
  bbox:
  - -95.67671203613281
  - 40.89944076538086
  - -95.67640686035156
  - 40.899627685546875
publishable: false
---

# 75000689 - Todd House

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

1853 Rev. John Todd house, west side of public square facing east across Park St.; frame clapboard, low-pitched gable ridge parallel to street, near-saltbox profile from 1868 L enlarged 1900 (west/north), bay window on south, front porch with geometric openwork, asphalt shingles, symmetrical openings: centre doorway, two sash windows at front and four on each side, small brick chimney near centre of roofline, small circular windows at front just under eaves. Photo: full-width front porch, openwork frieze/posts, two round attic vents, sign at right.

## Match decision / footprintProblem

Matched GERS score 38.8 dist 1.2 m but outline 283 m2 merges house (NW stepped portion, east facade x~3.6, width ~10.4 m N-S) with a large SE block (to x16.1,y-11.1) that is not the 1.5/2-storey Todd House; modelled only NW house portion inside outline, SE block omitted. footprintProblem too-big. Anchor (vertex-mean of merged outline) unverified and offset from house.

Footprint: Overture (overture-iowa-w123.json) GERS `987a8bf9-d154-4ce6-9f6c-f5dce79cd95a` v4.
Anchor is the footprint ring vertex-mean (-95.67661186, 40.89954179),
embedded in `sculpt.py` as FOOTPRINTS + WKB.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: regular strip-built doors/windows at nomination bay counts (no bowtie/X).
3. Materials/refinement: bands, water table/cornice, foundation, sign/date ticks. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.9, 0.88, 0.82, 1], roof [0.34, 0.32, 0.3, 1], accent [0.18, 0.22, 0.28, 1], texture clapboard.
Eave 5.2 m, total 7.5 m (nomination dimensions where given, else photo proportion).

## Gaps

- Independent judge not yet run; quality scores deliberately absent, not fabricated.
- Anchor unverified; footprint verdict `too-big` as above.

## Independent judge (Iowa W3-2, 2026-12-31)

Independent judge (did not sculpt) scored massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 2.0; mean 2.60, verdict **HELD**, status `held`, publishable false, footprint_problem `too-big`, review_status independent. Largest discrepancy: Porch roof is four separate dark gablets instead of one shallow full-width shed porch with geometric openwork frieze/posts; main gable is too steep/tall for the low-pitched near-saltbox, side sash render as dark bowtie/X shapes, south bay and centre door/front sash are barely legible, only one round attic vent reads. Merged outline's large SE block is omitted but anchor remains offset in it. Candidate hash differs from rounds/stage-3. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31, HELD pending independent re-judge)

Single shallow full-width shed porch roof (one roof_quad, no gablets) with stronger openwork frieze/posts, main ridge lowered 7.5→6.7 m, rear saltbox single slope, single-pane regular sash, south bay sash/cap clarified, both circular attic vents enlarged. Candidate == rounds/stage-5.gltf. Footprint too-big/anchor offset unchanged — redraw still owed. Status remains **held**; stage-4 judge scores above are unchanged and no new score is claimed. Re-judge required.

## Re-judge (Iowa W3-2 stage-5, 2026-12-31)

Independent re-judge (judge agent dddd8359-ce00-42eb-b592-be914894b035; did not sculpt, no sculpt/JUDGE/index edits) scored stage-5 candidate (candidate.gltf == rounds/stage-5.gltf, hash verified) against nomination Text/Photos from the iowa nps-cache (cache-first, no NPS fetch), standard render.png plus custom azimuth renders where the standard view hid the front (01001542, 08001043). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.5, footprint fit 2.0; mean 2.80. Verdict **HELD**, status `held`, publishable false, footprint_problem `too-big`, review_status independent. Ship everything with quality noted; iterate up to 10 rounds while improving.

Largest discrepancy: Single shallow full-width shed porch roof with openwork posts/frieze replaces the four gablets, ridge lowered, both circular attic vents read, south bay present. Still held: main roof remains steep/large for the low-pitched near-saltbox, side sash still render as dark bowtie/X shapes, centre door/front sash barely legible behind porch, and the merged 283 m2 outline's SE block is omitted while the anchor stays offset in it. Candidate == rounds/stage-5.gltf (hash verified).

Regression + detail pass: stage-5 compared with stage-3 judge findings — every stage-4 fix was attempted and none regressed massing/opening regularity beyond the bowtie/X glazing noted above (render triangulation alone not penalised); silhouette details (tower/battlements/dormers/porch/marquee/parapet as applicable) checked against nomination text/photos; no complexity added without evidence found.

Next fixes: Rebuild sash as regular flush rectangles, lower main pitch further toward saltbox profile, redraw footprint to house only and re-anchor.
