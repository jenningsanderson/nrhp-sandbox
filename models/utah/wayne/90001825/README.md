---
nrhp_ref: 90001825
name: Hanksville Meetinghouse--School
state: utah
county: wayne
city: Hanksville
address: Sawmill Basin Rd.
gers_id: 1ae3f8b1-4a7e-46ea-bf61-b5965980f086
overture_version: 2
status: finished
lon: -110.71495085
lat: 38.372541033333334
eave_height_m: 4.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001825.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001825.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001825
anchor:
  lon: -110.71495085
  lat: 38.372541033333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000030b60cac0ad5bc0827d2a5db02f4340e35b0eaac3ad5bc0a6f7e868b02f434001bad4adc3ad5bc0c55e8319ae2f4340206926cec0ad5bc00c25ee0cae2f4340f7e978ccc0ad5bc0944a7842af2f4340030b60cac0ad5bc0827d2a5db02f4340
  bbox:
  - -110.7150683
  - 38.3724991
  - -110.714892
  - 38.3725711
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
footprint_problem: none
---

# 90001825 — Hanksville Meetinghouse--School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Hanksville Meetinghouse--School (c.1914), Sawmill Basin Rd, Hanksville. Section 7 + Photos pp.1,3 viewed. One-story rectangular random-ashlar sandstone, stone foundation/lintels/sills, gable roof wood shingles, symmetrical fenestration: double-door main facade centered gable end to street, blank recessed plaque above, 4 evenly spaced 2/2 windows with transoms each side, 2 rear doors, small bell tower/cupola above entrance horizontal siding bell-cast pyramidal roof, scroll-sawn cornice brackets, two later exterior brick chimneys sides.

## Match decision

Top candidate score 52.1 (>=34, margin 21.3), name 'Hanksville Historic Meeting Hall' sim 0.65, 4.1m, 119m2 15.4x8.0m E-W rectangle; Hanksville School 94cd947a 1315m2 south rejected by name/size (modern school).
Anchor = footprint ring vertex-mean (-110.71495085, 38.372541033333334), never the NRHP
point [-110.71485623999996, 38.37249944400003]. Footprint 119.4 m2, dist 4.1 m,
score 52.1, sources ['OpenStreetMap'], name 'Hanksville Historic Meeting Hall'.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 4.4 m, total 8.6 m. Eave 4.4/ridge 7.2, cupola 8.6m photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 90001825 Hanksville Meetinghouse--School (Utah, wayne)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 4/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint-fit: 4/5

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: The bell tower/cupola above the entrance is a solid siding-coloured box with a pyramid cap — no bell opening, bell, or horizontal siding — so the silhouette feature reads as a rooftop block.
footprintProblem: none

## Critique

- Rectangular random-ashlar block, gable roof, centred gable-end double door with blank plaque above, and four evenly spaced side windows each side match Section 7/photo well.
- Scroll-sawn cornice brackets are misplaced as a row on the gable end; exterior side chimneys are present but one dominates the render as an oversized block behind the cupola.
- Ashlar texture is present but walls render smooth pale tan, not random sandstone with stone lintels/sills; wood-shingle roof is flat brown.

## Fix instructions (next round)

- Open the cupola: horizontal siding, arched/rectangular bell openings with visible bell, bell-cast pyramidal roof at photo proportion.
- Move brackets to the eaves/cornice, slim and correctly position the two later brick side chimneys, add stone lintels/sills and stronger ashlar colour/relief.
