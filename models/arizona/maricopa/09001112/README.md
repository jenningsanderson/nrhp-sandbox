---
nrhp_ref: 09001112
name: Palm Lane Gardens
state: arizona
county: maricopa
city: Phoenix
address: 101-115 E. Palm La.
gers_id: a4dc64ea-14ae-442b-a4d8-ca258d5a506b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.070522
lat: 33.46823212
eave_height_m: 6.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001112
sculpt: sculpt.py
anchor:
  lon: -112.070522
  lat: 33.46823212
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ede75e7182045cc0ae049ceff1bb4040e0ebb5ea84045cc0ae049ceff1bb4040e0ebb5ea84045cc0bee4daabeabb4040ede75e7182045cc0bee4daabeabb4040ede75e7182045cc0ae049ceff1bb4040
  bbox:
  - -112.0706126
  - 33.4680991
  - -112.0704616
  - 33.4683208
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001112 — Palm Lane Gardens

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

Modern garden apartments: eight two-story red-brick buildings + garages around courtyard/pool; modelled matched N-S apartment building (107/109 type, largest). Low-pitched hipped asphalt roof, brick firewall bisecting roof, deep eaves, vertical brick facade wall flush with eave concealing side-facing entry doors with geometric brick relief (concave on N-S buildings), front/rear balconies-terraces with steel frames/concrete decks/open railings, sliding glass doors, aluminum sliding windows. Text read; photos in text.

## Match decision

Chosen GERS `a4dc64ea-14ae-442b-a4d8-ca258d5a506b` v1, score 90.0, dist 0.0 m,
area 343.6 m², sources OpenStreetMap, USGS Lidar, margin vs best other candidate 63.9.
score90 point-in area343.6m2 rect14x24.5 one apartment building; complex principal building only, other 10 buildings/garages not modelled. identity flag complex.
Anchor = footprint ring vertex-mean (-112.07052200, 33.46823212), never the NRHP point
(-112.07050781399994, 33.46817371800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): modelled building (1 of 8 in complex; complex cap unchanged) detailed: segmented balcony terraces per bay with dividers, geometric brick relief grids and side-facing doors on entry walls, brick piers between bays, deep eaves.

Palette wall [0.58, 0.34, 0.28] / roof [0.38, 0.36, 0.34] / dark glass [0.08, 0.11, 0.15],
texture brick. Heights eave 6.0 m / total 7.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 09001112 Palm Lane Gardens (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF placeholder, photos in text. Identity flag: complex, matched building only.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.5/3.5/3.5/4.0/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Complex incompleteness: only one of eight two-story apartment buildings is modelled (garages and the other seven buildings absent), capping footprint fit despite the single building matching its footprint
footprintProblem: complex

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

The modelled N-S building has the low-pitched hipped asphalt roof, brick firewall bisecting the roof, deep eaves, entry-concealing brick wall boxes, front/rear balcony slabs with rails, and sliding-door/window rhythm on both floors. Red-brick palette/TEXTURE (renderer-ignored) is correct. Balconies run as continuous full-length slabs rather than segmented terraces, and geometric brick relief is only a trim panel on the east entry wall.

## Regression + detail check

Regression/detail: firewall, balconies and entry walls are evidenced defining features; openings regular/on-plane, no bowtie or accent-black geometry. The hold is complex identity/completeness, not single-building quality. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 3.5/4.0/4.0/4.0/2.5 = 3.60
Verdict: HELD
Largest discrepancy: Complex incompleteness: only one of eight two-story apartment buildings is modelled (other seven buildings and garages absent), capping footprint fit below the pass bar
footprintProblem: complex

Critique + regression: Stage-5 detailing verified: segmented balcony terraces per bay with dividers replace continuous slabs, geometric brick relief/side-facing doors on entry walls, brick piers between bays and deep eaves; low hipped asphalt roof with bisecting brick firewall and sliding-door/window rhythm on both floors read well front and opposite. Red-brick palette/texture (renderer-ignored) correct. Regression: none, added detail is evidenced. Mean clears 3.5 but footprint 2.5 (complex) fails the pass bar, so HELD.
