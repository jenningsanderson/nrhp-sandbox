---
nrhp_ref: '83002131'
name: Baker Woodframe Grain Elevator
state: oklahoma
county: texas
city: Baker
address: Off U.S. 64
gers_id: 4e48dc84-7c40-4b24-8e50-55968b81ad35
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -101.01746568
lat: 36.86980667
eave_height_m: 13.5
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002131
sculpt: sculpt.py
anchor:
  lon: -101.01746568
  lat: 36.86980667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000063d927db1b4159c0cae59a5d526f4240395a7ad91b4159c09eca0e96566f4240f1a1444b1e4159c05d099398566f42409182024a1e4159c06d9626005a6f4240e4d64922204159c09615d4015a6f4240d8b56224204159c08def8b4b556f42404a2fc5b01e4159c06370de49556f4240148f30b11e4159c0f8a57ede546f42407a9ff4cf1d4159c063e6a7dd546f4240d9be36d11d4159c088241f60526f424063d927db1b4159c0cae59a5d526f4240
  bbox:
  - -101.0175868
  - 36.8697011
  - -101.0173248
  - 36.8699343
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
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

# 83002131 — Baker Woodframe Grain Elevator

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge; identity_held assumptive, bins/sheds in footprint. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1926 Baker Riffe & Gilmore wood-plank elevator, corrugated metal, stepped gable metal roof; east loft two single + larger paired windows, east lean-to shed single door and open unloading entrance; south open bay loading window, single door, two loading spouts, small window at loft base; west loft two windows, gabled covered unloading entrance double swinging doors; north loft window, conveyor tube to two large storage bins behind. Photos viewed.

## Match decision

Chosen GERS `4e48dc84-7c40-4b24-8e50-55968b81ad35` v4, score 4.4, dist 35.6 m,
area 329.6 m², sources Microsoft ML Buildings. score4.4 dist35.6 area329.6, 23.3x25.8m includes bins/sheds; paired with 83002130, south position converges; identity_held assumptive (>25m), merged bins.
Anchor = footprint ring vertex-mean (-101.01746568, 36.86980667), never the NRHP point
(-101.01716927399997, 36.870143272000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.3×25.8 m block on footprint axes
   (u at 0°, centre offset 0.8,1.2), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 13.5 m / total 20.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: enlarged paired loading spouts and bays, conveyor gallery to bins, corrugated ribs. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 83002131 Baker Woodframe Grain Elevator
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: identity_held assumptive >25m (score 4.4, 35.6m, footprint includes bins/sheds); conveyor/bins modelled but loading spouts/bays simplified
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Stepped-gable elevator with lean-to sheds, storage bins and loft windows matches photo form; corrugated metal pale. South paired position converges, identity risk dominates.
Regression/detail check: Loft windows regular, bins present, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity_held assumptive >25m (score 4.4, 35.6m, footprint includes bins/sheds); conveyor/bins modelled but loading spouts/bays simplified
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged paired loading spouts and bays, conveyor gallery to bins, corrugated ribs). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
