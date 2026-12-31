---
nrhp_ref: '92000894'
name: Seeley, William Stuart, House
state: utah
county: sanpete
city: Mt. Pleasant
address: 150 S. State St.
gers_id: 8d225a4c-3c64-4d8d-b274-41c7ebded09d
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.4557635
lat: 39.5446135
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000894.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000894.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000894
anchor:
  lon: -111.4557635
  lat: 39.5446135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d3bf249529dd5bc068e7340bb4c54340d3bf249529dd5bc0618e1ebfb7c543401fdb32e02cdd5bc0618e1ebfb7c543401fdb32e02cdd5bc068e7340bb4c54340d3bf249529dd5bc068e7340bb4c54340
  bbox:
  - -111.455864
  - 39.544557
  - -111.455663
  - 39.54467
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000894 — Seeley, William Stuart, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1861 Seeley House, 2-story central-passage adobe stuccoed, rubble foundation, symmetrical east facade central doors both levels flanked by 2 windows each side/level, 2-over-2 sash, gable roof Greek Revival, 1.5-story rear wing west from north end, Greek Revival trim. Photo p.1 viewed.

## Match decision

Score 90 point-in 216 m2 margin 56.5; accepted.
Anchor = footprint ring vertex-mean (-111.4557635, 39.5446135),
never the NRHP point [-111.45573757999995, 39.544572161000076]. Footprint 215.5 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.4 m scaled from Section 7/photos
vs footprint; Overture height 4.605299949645996 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Judge reviews

# JUDGE — 92000894 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Symmetrical east facade present but windows bowtie/X and central doors both levels/trim not crisp
footprintProblem: none
Fix instructions: Planar 2-over-2 sash in exact symmetry, Greek Revival trim, clarify 1.5-story rear wing junction

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.
