---
nrhp_ref: '86000740'
name: Mount Pleasant National Guard Armory
state: utah
county: sanpete
city: Mount Pleasant
address: 10 N. State
gers_id: 6f433ed1-f106-4b4d-a209-5ceb11efead6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.45468499
lat: 39.54710824
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000740
anchor:
  lon: -111.45468499
  lat: 39.54710824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000dd66857d16dd5bc0c6c8edf208c643409df930d612dd5bc0964451fb08c6434085b762da12dd5bc0f96de3aa0dc64340d06adcf618dd5bc088fab8910dc64340e7acaaf218dd5bc0cb51dbe10ac64340e62a71781cdd5bc02a5a14d10ac64340fd6c3f741cdd5bc0782ba62d09c6434020f532e51edd5bc0a8af422509c643404f79cfdc1edd5bc09323f83a04c643405d7578631cdd5bc0639f5b4304c6434074b7465f1cdd5bc070815f7e02c643402f7315e618dd5bc040fdc28602c64340173147ea18dd5bc022b0cd2104c64340f5a8537916dd5bc0f22b312a04c64340dd66857d16dd5bc0c6c8edf208c64340
  bbox:
  - -111.4550107
  - 39.5469511
  - -111.4542747
  - 39.5472921
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000740 — Mount Pleasant National Guard Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1936-37 Mount Pleasant National Guard Armory, PWA Moderne: 2-story flat-roof long rectangular main block + flanking side wings, front in 3 sections by low-relief pilasters, center 3 recessed door panels + raised parapet, wings taller stepped parapets, vertical window panels at ends, plastered brick, rear NE garage addition. Photo p.1 viewed.

## Match decision

Named Memorial Hall Recreation Center score 90 point-in 1439 m2; trace incl wings/garage, model armory inset not filled; portion placement assumptive, identity held.
Anchor = footprint ring vertex-mean (-111.45468499, 39.54710824),
never the NRHP point [-111.45463647699995, 39.54705436800003]. Footprint 1438.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Memorial Hall Recreation Center. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.4 m scaled from Section 7/photos
vs footprint; Overture height 5.636661052703857 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (merged trace incl. wings/garage; cache cannot prove armory portion). Model cut to main block + flanking wings only (~45 m, garage excluded/not filled), pilaster sections widened, 3 recessed doors with recess frames, raised/stepped parapets, vertical end panels; planar openings, subdivided flat roofs.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 86000740 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity held; 59.4m merged trace incl wings/garage, front pilaster sections, 3 recessed doors, stepped parapets and chimney not readable
footprintProblem: merged
Fix instructions: Prove armory portion extent; model main block+wings only, pilasters, recessed doors, raised/stepped parapets, vertical end panels

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity/portion unproven in 1439m2 merged trace; model still 46.8m, tall chimney in photo absent, door lattice geometry
footprintProblem: merged
Regression check: Shrunk from 59.4m, pilaster sections/vertical panels added; door lattice unevidenced
Justification: PWA Moderne armory front sections readable, merged footprint and detail hold it. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
