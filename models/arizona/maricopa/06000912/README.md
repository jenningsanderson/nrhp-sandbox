---
nrhp_ref: 06000912
name: Wickenburg--Boetto House
state: arizona
county: maricopa
city: Wickenburg
address: 225 S. Washington St.
gers_id: 28a2af5f-6713-4faf-b5e8-72b412846c21
overture_version: 3
status: finished
held_reason: null
lon: -112.72921148
lat: 33.96617488
eave_height_m: 3.2
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000912.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000912.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000912
sculpt: sculpt.py
anchor:
  lon: -112.72921148
  lat: 33.96617488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000072666089ac2e5cc07885f4caabfb404031c22511ab2e5cc056cfee35a9fb40402cf180b2a92e5cc025fd625babfb40406d95bb2aab2e5cc048b368f0adfb404072666089ac2e5cc07885f4caabfb4040
  bbox:
  - -112.7292808
  - 33.9661014
  - -112.7291075
  - 33.9662457
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000912 — Wickenburg--Boetto House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed where digitized)

One-story adobe vernacular, L-shaped front-gable-and-wing, original ~31x32ft, steep intersecting gables, shed-roof enclosed NE porch, rear (S) kitchen and NW bathroom/screened-porch additions pre-1931, lime-stucco adobe on stone cobble foundation, molded concrete block porch base, 4/4 wood casements with wide trim, louvered gable vents, chimney at W wall by NW porch. Photos PDF viewed (front gable, porch left, screened addition right).

## Match decision

Chosen GERS `28a2af5f-6713-4faf-b5e8-72b412846c21` v3, score 40.5, dist 15.8 m,
area 127.2 m², sources OpenStreetMap, Microsoft ML Buildings, margin vs best other candidate 20.1.
score 40.5, dist 15.8m, area 127.2m2, name 'The Henry Wickenburg House' convergence; margin 20.1 over 16.5m2 shed. Diagonal footprint fits rotated lot/railroad alignment.
Anchor = footprint ring vertex-mean (-112.72921148, 33.96617488), never the NRHP point
(-112.72931995299996, 33.96634546000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 44°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.

Palette wall [0.82, 0.74, 0.62] / roof [0.42, 0.38, 0.34] / dark glass [0.08, 0.11, 0.15],
texture stucco. Heights eave 3.2 m / total 5.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 06000912 Wickenburg--Boetto House (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF digitized and viewed (front gable/porch/screened addition). Identity confident by name convergence.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Modelled ranges fill only about three-quarters of the diagonal footprint, so the NE enclosed porch and NW/rear additions are placed by inference rather than locked to footprint corners
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Intersecting steep gables on the main/wing ranges, shed-roof porch and rear/NW additions, chimney, foundation band and regular casement rhythm match the one-story adobe vernacular description. Openings sit on modelled wall planes, including gable vents; no floating or bowtie openings found. Palette is lime-stucco tan with dark wood/asphalt/metal roof and dark glass; renderer ignores the stucco wall texture (TEXTURE in candidate), so walls read flatter/paler in render than in the model. Accent is dark glass only, no accent-black masses.

## Regression + detail check

Regression/detail: window regularity and bay rhythm are clean, cross-gable intersection is present, porch/addition roofs are attached and roofed, chimney and vents are evidenced; no unevidenced tower/balcony/portico/cupola added. candidate.gltf is byte-identical to rounds/stage-3.gltf and sculpt.py build() contains the full final model.
