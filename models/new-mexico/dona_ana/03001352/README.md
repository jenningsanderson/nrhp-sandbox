---
nrhp_ref: '03001352'
name: Rio Grande Theatre
state: new-mexico
county: dona_ana
city: Las Cruces
address: 211 N. Downtown Mall
gers_id: 9548f8ed-944b-4bed-88fa-a8e9e1b2b2cd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; provisional score26.8 unnamed theatre-scale footprint
lon: -106.77859815
lat: 32.31095488
eave_height_m: 9.5
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001352
sculpt: sculpt.py
anchor:
  lon: -106.77859815
  lat: 32.31095488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000009417f439d2b15ac0632bc313d527404017c8fd58d2b15ac075d8333ad6274040c2ce030ed7b15ac05e6e8b8dd427404039bde6b0d6b15ac08322cca3d1274040e5733804d8b15ac0cb5e002bd1274040037976f9d6b15ac0990d32c9c8274040e6345541d6b15ac0f26ca00ac92740404bcf4fccd5b15ac089809e61c527404082bdd3aed3b15ac0ace0b721c62740409972cf04d4b15ac07bc674d7c82740406b813d26d2b15ac081b1be81c92740403582e8a4d2b15ac0e4f4f57ccd274040bf6b2b51d1b15ac09db8c1f5cd2740409417f439d2b15ac0632bc313d5274040
  bbox:
  - -106.7788096
  - 32.3107111
  - -106.7784007
  - 32.3112252
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; provisional score26.8 unnamed theatre-scale footprint
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001352 — Rio Grande Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (front facade, arcade detail, rear). 1926 two-story adobe Italian Renaissance Revival theatre, east front in red brick with horizontal cornice, ribbon of arches and dentils at roofline, round-arched 6/6 upper windows with white stucco between arches, central arched entry vestibule, flanking retail shops with prism-glass transoms and display windows, flat built-up roof, tall parapets, higher auditorium roof with stepped parapet, stucco rear.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Top candidate accepted provisionally: score 26.8 (<34) but nearest at 13.2 m with theatre-scale mass (1,384.7 m2, Overture height 11.29 m) on the Downtown Mall frontage; no named alternative. Outline L-shape includes the wider north front section from the 1933 rebuild/addition.
Chosen primary GERS `9548f8ed-944b-4bed-88fa-a8e9e1b2b2cd` v2, area 1384.7 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.77859815, 32.31095488), never the NRHP point (-106.77882324999996, 32.31070822200007).

Identity concerns: provisional/assumptive: unnamed footprint, score below 34; identity rests on nearest distance, scale, height and frontage.

Footprint problem: merged theatre + retail + 1933 front addition in one L-shaped outline; modelled as three explicit masses inside the outline.

## Model / stages / palette / heights

Frame: u along east front facade at -78.1deg (u+ southward), v eastward to front parapets at v=18.6 (north) and v=10.8 (centre); auditorium rear at v=-16.8.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 9.5 m / total 11.3 m. Eave 9.5 m/total 11.3 m; total anchored to Overture height 11.29 m, parapet/auditorium split from nomination form and photos.
Gaps/inference: relief rosettes/capitals/tile and sign lettering simplified or omitted; south block use inferred from outline.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: red-brick Italian Renaissance facade replacing beige overlapping slabs: flat roofs behind tall parapets, arch ribbon + dentils at roofline, round-arched upper windows, projecting central vestibule, retail plate glass with prism-glass transoms, marquee and tall vertical sign; provisional identity/oversize footprint still flagged, not claimed. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Provisional identity unchanged and not endorsed. Historic theatre bay delimited by piers, raised to 10.0 m with arch ribbon/dentils confined to it; neighbouring frontage flanks and east merged mass demoted to 6.2-6.4 m, plainer, smaller windows; stucco rear/side fenestration added (was blank). Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 03001352 Rio Grande Theatre

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/03001352-sheet.jpg, 03001352-render.png) and compared with nomination Section 7 text (cache-nm6/03001352-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/03001352-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2/2/2/2 = 2.10
Verdict: HELD
Largest discrepancy: PROVISIONAL IDENTITY + SCALE: unnamed 1,384.7m2 footprint is ~1.8x nomination tract (58x142ft, 0.185 acre, ~765m2); red-brick Italian Renaissance facade with arch ribbon/dentils/retail shops rendered beige overlapping rotated masses with pyramidal roofs.
footprintProblem: merged

## Evidence critique
Identity rests only on nearest (13.2m), theatre scale/height and Downtown Mall frontage, score 26.8; no named alternative but outline likely merges neighbouring frontage/1933 addition. Verify identity/footprint split before publishing. Arched upper windows tiny on side, central vestibule and prism-glass shops absent.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
PROVISIONAL IDENTITY flagged: red-brick facade, arch ribbon/dentils, round-arched upper windows, vestibule, retail prism-glass, marquee/sign now present; footprint ~1.8x nomination tract merges neighbouring frontage, rear/side blank. Quality judged, identity not endorsed. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: Provisional identity and oversize merged footprint (~1.8x tract).
footprintProblem: merged

## Re-judge (stage 6)
Theatre bay delimited/raised with arch ribbon/dentils, round-arched upper windows, vestibule, prism-glass, marquee/sign and rear fenestration; neighbouring merged masses still dominate. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Provisional identity and oversize merged footprint (~1.8x tract); identity not endorsed.
footprintProblem: merged
