---
nrhp_ref: 05001199
name: Kirk, Sennett and Bertha, House
state: kansas
county: anderson
city: Garnett
address: 145 W. Fourth Ave.
gers_id: a10e1ff7-45e1-451b-9743-7d248e5e7c96
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; named candidate 50m, library footprint rejected
lon: -95.24378667
lat: 38.28131692
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001199
sculpt: sculpt.py
anchor:
  lon: -95.24378667
  lat: 38.28131692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ff61a64899cf57c01722f13c022443404023224699cf57c051aa33ad032443400536e7e099cf57c010e9b7af032443401157cede99cf57c021c43afa04244340bc804d8c9bcf57c0c8c0f00005244340b05f668e9bcf57c0222697b50324434003441c469ccf57c0e0641bb8032443400960144e9ccf57c0669d96c4fe2343406ae7ea7d99cf57c0d7e2aeb9fe2343407608d27b99cf57c0f499fdcbff234340bee8e1ba98cf57c0365b79c9ff234340d62ab0b698cf57c058e36c3a02244340ff61a64899cf57c01722f13c02244340
  bbox:
  - -95.2439151
  - 38.2812111
  - -95.2436959
  - 38.2814027
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; named candidate 50m, library footprint rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001199 — Kirk, Sennett and Bertha, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD 3/3/3/4/3 = 3.2 (footprintProblem none; identity_held remains); stage-5 fix awaiting re-judge.

## Evidence
1913 2.5-story Colonial Revival weatherboard house, limestone foundation, main block 52x42 ft side-gabled red metal roof, rear wing 36x14 ft hipped, Palladian front dormer, full-length south porch on stone posts with balustrade, central entry, second-floor bank of three, east+central chimneys, enclosed east sunroom. Section 7 read, Photos viewed. Mapillary not used — NPS text/photos sufficient.

## Match decision
Point-in-footprint candidate e2f5307e (1060.5 m2) explicitly REJECTED: it is the Garnett Public Library immediately east, per nomination setting. Chosen named candidate a10e1ff7 v3 "Sennett and Bertha Kirk House", score 20.7, dist 50.3 m, area 330.2 m2, span 19.2x21.3 m. Identity confidence medium-high by name/size/corner lot; identity_held flagged.
Anchor = footprint ring vertex-mean (-95.24378667, 38.28131692), never the NRHP point [-95.24312117499994, 38.281323712000074].

## Model / stages / palette / heights
1. Massing: footprint-rooted documented dimensions, roof form per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: foundation/cornice bands, porch/pavilion/cupola, chimneys, steps/rails as documented.
5. Fix (judge largest discrepancy: Palladian dormer buried in oversized steep roof, 2nd-floor bank illegible): main roof lowered 10.2→9.4 m (medium pitch per nomination), dormer rebuilt breaking the eave on the south facade (front proud of the roof slope, verified in render) and enlarged (3.2 m wide, central arched Palladian light + sidelights, sill band), central bank/flankers enlarged with sill/header courses reading above the porch roof. Regression check vs stage-3: no new undocumented features; window rhythm unchanged.
Heights eave 7.0 m / total 9.4 m from documented form and photo proportion (see sculpt.py).
Gaps/inference: unseen elevations follow documented rhythm; ornamental detail simplified; colors from nomination text (photos B/W).

## Judge reviews

# Judge — 05001199 Kirk, Sennett and Bertha, House

Independent judge (ks2), not the sculptor. Evidence: nomination Section 7 and Photos
(cache-ks2-5) vs render of candidate.gltf. 1913 2.5-story Colonial Revival weatherboard
house, 52x42 ft side-gabled main block, 36x14 ft hipped rear wing, red metal roof,
Palladian front dormer, full-length south porch on stone posts with balustrade, central
entry, second-floor bank of three flanked by smaller/larger windows, east and central
chimneys, enclosed east sunroom, limestone foundation.

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: the Palladian front dormer is buried and illegible in an oversized, steep red front roof slope, and the documented second-floor front window bank does not read clearly above the porch roof in the render.
footprintProblem: none

Critique: massing/roof 3 — main block, rear wing, sunroom and porch are present and
proportionate in plan, but the main gable roof dominates the elevation more than the
medium-pitch roof in the photo and swallows the dormer. Openings/bays 3 — code places
the central bank of three, flankers, tripartite first-floor windows and regular side/rear
windows, yet several front openings are obscured/weak in the render. Features 3 — stone
porch posts, columns, rails, porch-roof balustrade, steps and both chimneys are modelled;
Palladian dormer detail and porch ornament are simplified. Materials/color 4 — cream
weatherboard, red metal roof and pale limestone read correctly. Footprint fit 3 — named
candidate chosen over the adjacent library footprint is defensible by name/size/corner
lot, and model extent approximates the 19.2x21.3 m footprint, but identity remains held
because the NRHP point falls in the library footprint.

Regression/detail check: window placement is regular with no irregular overlapping
openings; silhouette chimneys and sunroom are correct in kind, no statue/spire confusion,
no signage expected; dormer is the weak silhouette detail. Fix round should enlarge/
raise the front dormer with a legible Palladian opening and reduce roof dominance without
adding undocumented complexity.

## Re-judge stage-5 (independent, not sculptor/fixer)
Evidence: Section 7 + Photos (cache-ks2-5) vs stage-5 render, compared with stage-3.
Final scores: 3.5/3.5/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Palladian dormer now breaks the eave and is visible, but still reads as a small single dark light in a dominant steep red roof slope, not the wide Palladian dormer in the photo; front second-floor bank remains partly obscured by roof/porch geometry in render.
footprintProblem: none
Critique: massing/roof 3.5 (lowered roof, porch/sunroom/rear wing proportionate), openings/bays 3.5 (enlarged bank/flankers with courses, regular rhythm), features 3 (porch posts/rails/steps/chimneys present, dormer detail simplified), materials/color 4 (cream weatherboard/red metal/limestone), footprint fit 3 (named candidate defensible, identity_held remains as NRHP point in adjacent library footprint).
Regression/detail check: no irregular/overlapping windows vs stage-3, no undocumented complexity; chimneys/sunroom silhouette correct, no signage/statue/spire expected, dormer remains weak silhouette detail.
