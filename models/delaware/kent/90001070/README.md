---
nrhp_ref: '90001070'
name: Saxton United Methodist Church
state: delaware
county: kent
city: Bowers
address: Jct. of Main and Church Sts.
gers_id: 2f900229-48fd-4841-9e6c-2eced41e1126
overture_version: 4
status: held
lon: -75.40336718
lat: 39.05837622
eave_height_m: 3.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001070.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001070.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001070
anchor:
  lon: -75.40336718
  lat: 39.05837622
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cb47f718d1d952c0034356b77a874340c49b9031d2d952c057ebc4e5788743401211fe45d0d952c0ff4f0f1b7687434019bd642dcfd952c0aba7a0ec77874340cb47f718d1d952c0034356b77a874340
  bbox:
  - -75.4034542
  - 39.0582918
  - -75.4032701
  - 39.0584325
publishable: false
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001070 — Saxton United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed. 1879 (moved 1893) long narrow one-story gable-front Gothic frame church 40'5 x 24'5 (12.3x7.4m), steep asphalt gable, pyramidal asphalt-shingled bell cupola with modillions/jigsawn bracketing at east/front end, round multi-light window above narthex, board-and-batten with decorative arch pattern on front gable, 9' wide gable apse projecting ~3' at west end with stained-glass west window, gable double-door narthex ~6' deep x 8'4 wide at east end, four 3/2 lancet windows each side, cement-block exterior chimney on south eave wall. MATCH REASSIGNED: top candidate a4a4f8b1 is the neighbouring house west; chosen 2f900229 (score 33.8, dist 6.2m, 116.8m2 ML square) contains the church's exact published location (39.05837,-75.403343) at SW corner of Main/Church; ML square approximates the rotated 12.3x7.4m rectangle, nave modelled to documented dims inside it, front +u (southeast). Anchor unverified, footprintProblem merged/approximate ML square.
Frame u at -45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: reassigned with evidence - exact location point inside chosen footprint; top candidate is adjacent house; ML square vs documented rectangle flagged. Chosen GERS 2f900229-48fd-4841-9e6c-2eced41e1126 v4,
score 33.8, dist 6.2 m, area 116.8 m2,
Overture height 3.987626075744629, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 6.2m']. NRHP point [-75.40346389599995, 39.05845126200006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.40336718, 39.05837622), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (board-and-batten), trim bands,
   cornices/chimneys/dormers/tower detail as documented; lettering not modelled.

Heights: eave 3.6 m, total 10.4 m. Eave 3.6/ridge 7.0m steep gable (Photos), cupola belfry to 8.6m, pyramidal cap 10.4m; Overture height 3.99m is eave-ish, not total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched/lancet openings.

## Uncertainties

Anchor unverified. See MATCH note in Evidence for footprint decomposition /
reassignment / merged-complex flags where applicable.

## Stage 5 (fix round)
Judge's largest discrepancy fixed: the squat cupola swallowed by the nave roof
was rebuilt taller and narrower per Photos pp.1,3 — skirt/base astride the
ridge at the front end, belfry walls 7.05–9.0 m with tall lancets on all four
faces, trim cornice at 8.95–9.18 m, and a steep pyramidal cap 9.18–11.6 m
(total height 10.4 → 11.6 m). Modillion/jigsawn bracketing now runs on all
four cupola sides. Related items: accent desaturated from saturated blue to
muted slate; side board-and-batten battens densified to a regular 1.2 m rhythm
and decorative battens added on the front gable with tops following the roof
slope. Footprint limit unchanged and not fixable by geometry: the chosen
footprint is a merged/approximate ML square (116.8 m2) rather than the true
12.3x7.4 m church outline, so footprint fit remains below bar; the nave stays
sized to documented dimensions inside it and the anchor stays unverified.
Render-checked against Photos pp.1,3: cupola now stands clear of the roof
with the tall belfry/steep cap silhouette. candidate.gltf =
rounds/stage-5.gltf (byte-identical), 146,507 bytes, 978 triangles.

## Judge reviews

# Judge — 90001070 Saxton United Methodist Church (independent, KJ15)

Final scores: 3.5/4.0/3.0/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Bell cupola is squat and partly swallowed by the nave roof — belfry and pyramidal cap are far less tall/steep and prominent than in the photos, weakening the church's defining silhouette.
footprintProblem: merged

Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: medium, reassigned — top candidate is the neighbouring house; chosen ML footprint 2f900229 contains the church's published location at Main/Church, but it is an approximate ML square (116.8 m2) for a documented 12.3x7.4 m rectangle plus apse/narthex, so placement/scale inside it is inferred.
Justification: Gable-front nave, east narthex with pointed-arch double doors, west apse, four lancets per side, lancets flanking the narthex, round window above it, apse stained-glass window and south exterior chimney all match text and Photos 1/3, giving the best openings score here. Deductions: cupola proportion (above), decorative arch-pattern board-and-batten on the front gable missing (side battens are sparse), jigsawn bracketing/modillions only token brackets, and saturated blue doors/windows overstate the accent. White board-and-batten and asphalt roof colours are right. Footprint fit fails the bar because the model is sized from documented dimensions inside an approximate merged/ML square rather than rooted in a true church outline.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 4.0/4.0/3.5/3.5/2.5 = 3.5
Verdict: HELD
Largest discrepancy: Footprint is a merged/approximate ML square (116.8 m2), not the true 12.3x7.4 m church outline, so the model is sized from documented dimensions inside it with an unverified anchor — a limit geometry cannot fix.
footprintProblem: merged
Justification: candidate.gltf verified byte-identical to rounds/stage-5.gltf and rendered with pipeline/render_gltf_png.py against cached Photos pp.1,3 and Text Sec.7. Stage-5 fix addressed the prior largest discrepancy: the cupola is rebuilt taller and narrower astride the ridge, with tall belfry lancets on all four faces, cornice, modillion/jigsawn bracketing on all sides and a steep pyramidal cap to 11.6 m, restoring the defining silhouette in the photos; accent desaturated to muted slate, side battens densified to a regular rhythm and front-gable battens added following the roof slope. Massing/roof 4.0 and openings/bays 4.0: gable-front nave, east narthex with pointed-arch double doors, west apse, four lancets per side, round window above narthex and south exterior chimney all match. Features 3.5: bracketing/battens present, but the decorative arch pattern on the front gable is still rendered as straight battens. Materials/color 3.5: white board-and-batten, asphalt roof, muted slate accent. Footprint fit 2.5, below the pass bar, for the merged ML square above; mean reaches 3.5 but footprint fit <3 holds the verdict. Regression check: no irregular openings or unevidenced complexity added. Identity confidence: medium, reassigned with evidence — chosen footprint contains the church's published location at Main/Church and the top candidate is the neighbouring house, but placement/scale inside the ML square is inferred.
