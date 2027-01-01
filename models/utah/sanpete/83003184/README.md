---
nrhp_ref: '83003184'
name: Andersen, Lars S., House
state: utah
county: sanpete
city: Ephraim
address: 213 N. 200 East
gers_id: 3cfcf597-4713-4f38-8ec1-a8375d877738
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.58212348
lat: 39.3637824
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003184.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003184.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003184
anchor:
  lon: -111.58212348
  lat: 39.3637824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f2370da42e55bc0583101648dae43408cdafd2a40e55bc0583101648dae43408cdafd2a40e55bc0eaaae57393ae43404983dbda42e55bc0eaaae57393ae43407f2370da42e55bc0583101648dae4340
  bbox:
  - -111.5822055
  - 39.3636899
  - -111.5820415
  - 39.3638749
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003184 — Andersen, Lars S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Pair-house stages: stone square-cabin SW room + two adobe rooms = 3-room Type II, symmetrical 6-opening facade, long overhanging facade porch on stylized square columns with scrollwork, carved window moldings; late-19c brick 1.5-story T-plan addition at north rear with corbelled brick raking eaves/cornice returns. Photo p.1 long porch facade viewed.

## Match decision

Score 90 point-in 289 m2 margin 75.6; accepted, trace incl rear addition.
Anchor = footprint ring vertex-mean (-111.58212348, 39.3637824),
never the NRHP point [-111.58218282399997, 39.363702732000036]. Footprint 288.6 m2,
dist 0.0 m, score 90.0, sources ['Esri Community Maps'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.2 m scaled from Section 7/photos
vs footprint; Overture height None m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Stage palettes split: adobe main block (tan stucco), stone square-cabin section in pale trim, late brick T addition in brown roof-mat walls; plan inset from trace, 6-opening facade retained, scroll-column porch with brackets/rail; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 83003184 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Whole building saturated red, erasing stone square-cabin + adobe pair-house vs late brick T addition; 289m2 trace stretches plan
footprintProblem: too-big
Fix instructions: Split palettes stone/adobe/brick by stage, shorten to documented rooms, 6-opening facade, scroll-column porch

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: 289m2 trace still stretches plan (19.2m); stone/adobe/brick stages only coarsely differentiated, roof too red-brown
footprintProblem: too-big
Regression check: Materials differentiated and porch openings regularized vs stage-3 saturated red; no opening regression
Justification: Long facade porch on columns and rear T readable vs photo, scale/materials below bar. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
