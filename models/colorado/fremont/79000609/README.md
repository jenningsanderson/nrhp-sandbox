---
nrhp_ref: 79000609
name: McClure House
state: colorado
county: fremont
city: Canon City
address: 323-331 Main St.
gers_id: 3f6c4b0a-c1c7-43ce-bd76-04bbe9930425
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.24244944
lat: 38.439981440000004
eave_height_m: 9.9
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000609.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000609.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000609
sculpt: sculpt.py
anchor:
  lon: -105.24244944
  lat: 38.439981440000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000086449039854f5ac0ed45b41d53384340a92b442c874f5ac03cbb213251384340459a1d4e854f5ac0eba05c644c384340718797f1804f5ac0fb134b8050384340d518becf824f5ac00468a55a5538434086449039854f5ac0ed45b41d53384340
  bbox:
  - -105.2426253
  - 38.4398313
  - -105.2422451
  - 38.4401048
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000609 — McClure House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; commercial block arched windows. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The three parts are the main section, a three-story building standing at the corner; the back section, an attached two story structure with a mansard roof, situated along 4th Street; and the west section, a two story structure attached to the main section on Main Street. The building material is brick set is courses of stretcher bond. The main or north facade has eighteen bays, the east facade eleven bays. The windows on the second and third stories are tall, narrow, two-sashed and double-hung. Those along the north facade have decorative treatment consisting of radiating voussoirs with keystone on the second story, and a flat arch with keystone on the third story. At the roof line both the main and west sections have an attractive decorative treatment in their corbelling and cornicework.

## Match decision

Chosen GERS `3f6c4b0a-c1c7-43ce-bd76-04bbe9930425` v1, score 26.1, dist 13.9 m,
area 522 m², sources OpenStreetMap. score 26.1 dist 13.9m area 522m2 margin 5.6.
Anchor = footprint ring vertex-mean (-105.24244944, 38.439981440000004), never the NRHP point [-105.24208788499999, 38.439937618000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.2×19.2 m block on footprint axes
   (u at 30.8°, front at +v), flat roof per nomination/photo.
2. Openings/features: 8 front bays × 3 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; commercial block arched windows.

Heights eave 9.9 m / total 10.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick/stone walls [0.6, 0.48, 0.38, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 79000609 McClure House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/3/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: eighteen-bay main facade, mansard back section and corbelled cornice reduced to eight generic bays
footprintProblem: none
