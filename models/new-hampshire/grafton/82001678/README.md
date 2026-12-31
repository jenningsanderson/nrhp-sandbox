---
nrhp_ref: 82001678
name: Thayer's Hotel
state: new-hampshire
county: grafton
city: Littleton
address: 136 Main St.
gers_id: fc11ad6a-413a-4d03-823a-8ea6b069d7e3
overture_version: 1
status: finished
held_reason: null
lon: -71.77444081
lat: 44.30670939
eave_height_m: 11.0
total_height_m: 19.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001678.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001678.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001678
sculpt: sculpt.py
anchor:
  lon: -71.77444081
  lat: 44.30670939
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f98150838ef151c0027e8d2441274640cfa91a738df151c07d1700f445274640e0af13a88ff151c05f12c2fe46274640814bb6708ff151c0ac4dad08482746401ad6f95c92f151c02e6e484849274640673c5b5194f151c0151dc9e53f27464068e90ab691f151c0fe6a69c93e274640744f0dea91f151c0512745d03d2746401650a8a78ff151c0cf62ced83c2746408d55945c8ff151c081abe1c73d274640f98150838ef151c0027e8d2441274640
  bbox:
  - -71.7746776
  - 44.3065444
  - -71.7742584
  - 44.3069239
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 495f6d67-e817-46f5-a782-c7e4816f3e9f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001678 — Thayer's Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

3.5-story temple-form Greek Revival hotel, monumental Greek Doric portico, corner pilasters, steep roof seven gabled dormers per slope, large octagonal cupola paired round-arch sash tent roof, 5x3 bay fenestration, balconies with scroll consoles center front, oriel windows sides, 1907 one-story dining wing front and three-story rear bedroom wing. Photo 1 viewed.

## Match decision

REJECTED top 27ceee87/903688b4/44a8cb3d small commercial footprints 291-375m2 at point. Reassigned fc11ad6a v1 score30.1 dist27.2m area858.6 name Thayer's Inn class hotel floors3 - name/size/identity convergence.
Identity: confident by name/class: Thayer's Inn hotel 858m2; nearer small commercial blocks rejected.
Anchor = footprint ring vertex-mean (-71.77444081, 44.30670939), never the NRHP point [-71.77399310199996, 44.30661902200006].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 0.0°).
2. Openings/features: bay rhythm, doors, windows, dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, crosses/clocks as documented; lettering not modelled.
5. Stage-5 fix (HELD judge round): dormers increased from four to the documented seven per slope at even rhythm (narrower, regular); Doric portico columns moved clear of the front wall to u=13.35 with bases, entablature and pedimented portico roof; scroll consoles added under centre balconies. 5x3 bay rhythm unchanged.

Heights eave 11.0 m / total 19.2 m from nomination form and photo proportion.
Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 82001678 Thayer's Hotel
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: Only four dormers per slope versus seven documented, and Doric portico columns are embedded in the front wall.
footprintProblem: complex
Temple-form hotel, steep gable, octagonal cupola, dining wing and rear bedroom wing are attempted.
5x3 bay rhythm and center balconies/oriels are simplified; dormer count is short.
Cupola tent roof and paired round-arch sash are hinted; scroll consoles absent.
Named Thayer's Inn footprint is convincing, but the multi-wing complex fit is only partial.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Multi-wing massing/dining wing remain crude and portico pediment is a thin slab, though columns now stand clear.
footprintProblem: complex
Stage-5 gives the documented seven dormers per slope at even rhythm, moves Doric columns clear of the front wall with bases/entablature, and adds balcony scroll consoles.
Window/dormer regularity maintained, no added unevidenced complexity. Improvement over prior 3.2 clears the bar.
