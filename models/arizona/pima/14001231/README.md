---
nrhp_ref: '14001231'
name: Shrine of Santa Rita in the Desert
state: arizona
county: pima
city: Vail
address: 13260 E. Colossal Cave Rd.
gers_id: a7d0e788-c061-4d33-badb-7cf9b3b4dfda
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held merged campus footprint
lon: -110.71156478
lat: 32.04974154
eave_height_m: 4.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001231
sculpt: sculpt.py
anchor:
  lon: -110.71156478
  lat: 32.04974154
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000535dc0cb8cad5bc00122b3695b064040ff5e65c88cad5bc07a92cf8657064040efa3bf3c89ad5bc04a0e338f57064040fbc4a63a89ad5bc0c537143e5b064040fbc4a63a89ad5bc0e308089c5b06404090847d3b89ad5bc0c48d00135d064040d3c1fa3f87ad5bc0188c5b165d0640401b5def4886ad5bc03c061a225d0640402079e75086ad5bc0487bcdbc66064040f60da72787ad5bc01ffc1fbb66064040f3b0ab248dad5bc0a88306ac6606404059d5dc1b8dad5bc0402dab5560064040ed94b31c8dad5bc0ca1c26755d06404053910a638bad5bc0b2da57795d0640405fb2f1608bad5bc0e9dfe46d5b064040535dc0cb8cad5bc00122b3695b064040
  bbox:
  - -110.7117397
  - 32.0495461
  - -110.7113211
  - 32.0500103
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; identity_held merged campus footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14001231 — Shrine of Santa Rita in the Desert

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1935 Mission/Spanish Colonial Revival lime-plaster adobe (now white), red clay tile gable, NW bell tower with bronze bell+cross, arched tripartite lancet windows sides, large south tripartite, rose windows, north double doors, pilasters/buttresses, side rooms at altar end, east chimney. Section 7 read.

## Match decision

Chosen GERS `a7d0e788-c061-4d33-badb-7cf9b3b4dfda` v2, score 90.0, dist 0.0 m,
area 1599.2 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
identity_held: point-in merged 1599m2 footprint incl rectory/new church; shrunk to documented nave 36x27ft+altar rooms at anchor.
Anchor = footprint ring vertex-mean (-110.71156478, 32.04974154), never the NRHP point
(-110.71151811099998, 32.049696260000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20×11 m modelled mass on footprint axes
   (u at 90°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 5.0 m / total 8.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: nave 20x11 shrunk to documented 36x27ft (11x8.2m) with altar rooms; tower capped so total incl cross =8.2m; tripartite lancets, rose disc, bell in arch, stepped buttresses. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.93, 0.9, 0.84, 1] roof [0.64, 0.32, 0.22, 1] accent(dark glass) [0.11, 0.16, 0.22, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 14001231 Shrine of Santa Rita in the Desert

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 2/3/4/4/2 = 3.0
Verdict: HELD
Largest discrepancy: merged 1599 m2 campus footprint; nave modelled 20x11 m vs documented 36x27 ft nave plus altar rooms, tower rises to ~11.5 m vs stated 8.2 m total
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
White lime-plaster walls, red clay-tile gable, NW bell tower with cross, gothic/lancet side windows, rose disc, buttresses, side rooms and east chimney are recognizable. Tripartite lancets simplified to single openings, bronze bell not legible, altar-end room placement/scale distorted by merged anchor. Identity cap applied.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: merged 1599 m2 campus footprint incl. rectory/new church; model at merged anchor
footprintProblem: merged

### Critique
Nave shrunk to documented 36x27 ft (11x8.2 m) with altar-end side rooms, tower capped at stated 8.2 m total incl. cross, arched tripartite lancets both sides, large south tripartite, rose window, bell in arch, stepped buttresses/pilasters per Section 7. White lime-plaster adobe [0.93,0.9,0.84] with red clay tile [0.64,0.32,0.22] correct. Form scores pass, but identity cap honest: merged footprint, footprint 2, so HELD.

### Regression / detail check
Vs stage-3: overscale nave/tower corrected to documented dimensions - clear improvement. Lancet openings regular tripartite rhythm, no irregular overlap (busy render lines are mullions/triangulation). Bell/cross/rose/buttress silhouette documented; no unevidenced dormers/signage/statues.
