---
nrhp_ref: '11000568'
name: Adams, James P. and Sarah, House
state: arizona
county: pima
city: Tucson
address: 5201 N. Camino Escuela
gers_id: f8ea6950-8976-4feb-b306-f23422819e35
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.936241
lat: 32.3033143
eave_height_m: 3.9
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000568
sculpt: sculpt.py
anchor:
  lon: -110.936241
  lat: 32.3033143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000064f5fd8aebbb5bc04c039a63d426404086072868eebb5bc0707d586fd42640404546ac6aeebb5bc0b8edd68dd2264040cd3a8842f0bb5bc088693a96d2264040ea984e46f0bb5bc001a60c1cd0264040d406cce8ecbb5bc01eedc90dd0264040c8e5e4eaecbb5bc001ac448fce264040c4ef0115e9bb5bc0f673547fce26404006b17d12e9bb5bc0e38c614ed0264040d74922a0e7bb5bc0d14f8248d02640405acc199be7bb5bc0b78b7ad2d32640406b9093d3e8bb5bc0340983d7d3264040c493ddcce8bb5bc0382adc97d8264040299bcd3eeabb5bc04a67bb9dd8264040a618d643eabb5bc0da75cafed4264040cf35278aebbb5bc0ecb2a904d526404064f5fd8aebbb5bc04c039a63d4264040
  bbox:
  - -110.9365402
  - 32.3031768
  - -110.9360111
  - 32.3034856
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000568 — Adams, James P. and Sarah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1937/38 Joesler Pueblo Revival, 2120 sq ft, cubic stucco mud-adobe forms, rounded parapets varying height, flat roofs, projecting vigas, screened entry porch with hewn frame/parapet, steel casements brown, stepped chimney parapets. Section 7 read.

## Match decision

Chosen GERS `f8ea6950-8976-4feb-b306-f23422819e35` v2, score 37.9, dist 2.1 m,
area 887.5 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 2.1m'].
score37.9 dist2.1m area888m2 incl terraces/garage; shrunk to main house cubic mass.
Anchor = footprint ring vertex-mean (-110.93624100, 32.30331430), never the NRHP point
(-110.93607858399997, 32.30319337700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30×18 m modelled mass on footprint axes
   (u at 11.0°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.9 m / total 5.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: 30x18 blocks shrunk to ~188m2 documented 2120sqft cubic blocks with rounded corners; screened porch rebuilt open L with hewn dark frame, screen panels+mullions and 45deg entry face under parapet cap only; stepped chimney parapets. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.9, 0.85, 0.76, 1] roof [0.8, 0.76, 0.7, 1] accent(dark glass) [0.14, 0.11, 0.09, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 11000568 Adams, James P. and Sarah, House

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 2/3/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: model extent 30x18 m rectangular blocks far exceed 2,120 sq ft special-shaped house; L-shaped screened porch with 45-degree entry is a solid slab, not screened porch
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Cubic flat-roof forms, varying parapet heights, vigas, chimneys and off-white stucco evoke Pueblo Revival, but rounded parapet edges, stepped chimney parapets and hewn screened entry frame are absent/simplified. Footprint 888 m2 includes terraces/garage and model overfills it rather than shrinking to documented house.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/3/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: footprint 888 m2 incl. terraces/garage far exceeds 2,120 sq ft house; openings sparse/tiny in render
footprintProblem: too-big

### Critique
Cubic stucco mud-adobe blocks now ~188 m2 vs documented 2,120 sq ft (197 m2), rounded parapet corners, projecting vigas, stepped chimney parapets, and open L-shaped screened entry porch with dark hewn frame, screen panels/mullions and 45-degree entry face under parapet cap - all per Section 7 and visible in render. Pale stucco palette [0.9,0.85,0.76] plausible; brown steel casements inferred rhythm, sparse. Lower-level garage/terraces in footprint not modelled, hence footprint cap 2.

### Regression / detail check
Vs stage-3: 30x18 m blocks shrunk to documented area and solid porch rebuilt open/screened - clear improvement, no regression. Openings regular, no overlap. Vigas/chimney parapets/porch silhouette documented; no unevidenced dormers/signage.
