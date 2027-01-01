---
nrhp_ref: '83002130'
name: Baker Woodframe Elevator
state: oklahoma
county: texas
city: Baker
address: SR 2847
gers_id: 423ced87-5edd-4dd2-bffc-3c8dd49ff2e7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -101.01821897
lat: 36.87062592
eave_height_m: 13.0
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002130.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002130.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002130
sculpt: sculpt.py
anchor:
  lon: -101.01821897
  lat: 36.87062592
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007fec3f7c2a4159c07b489d256d6f4240af70dc732a4159c0c1c018366f6f42402c1f93d6294159c0af8339306f6f424008a5d4ca294159c0490e7d1c726f42401a9afc602a4159c05a4b5c22726f42404a1e99582a4159c0fac6212c746f4240e424de4b2b4159c0f4c13236746f4240a89663682b4159c07543ae2f6d6f42407fec3f7c2a4159c07b489d256d6f4240
  bbox:
  - -101.0182744
  - 36.8705184
  - -101.0181758
  - 36.870734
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

# 83002130 — Baker Woodframe Elevator

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge; identity_held assumptive, paired Baker elevators. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1926 Baker Kimber Milling wood-frame elevator, metal siding, stepped gable roof, horizontal support beams 3-4 ft apart; south unloading doors missing, loft single windows south/east/north, west loft loading bay, west single ground door, north double-door supply shed + double-door unloading entry. Photos viewed.

## Match decision

Chosen GERS `423ced87-5edd-4dd2-bffc-3c8dd49ff2e7` v4, score 11.1, dist 28.9 m,
area 152.9 m², sources Microsoft ML Buildings. score11.1 dist28.9 area152.9, 8.7x23.8m long footprint includes shed/unloading run; paired with 83002131 south elevator, relative north/south positions converge; identity_held assumptive (>25m).
Anchor = footprint ring vertex-mean (-101.01821897, 36.87062592), never the NRHP point
(-101.01785388599995, 36.87058231200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.7×23.8 m block on footprint axes
   (u at 0°, centre offset -0.5,0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 13.0 m / total 19.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: enlarged loft windows/loading bay, stepped spout, corrugated ribs and sign band. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 83002130 Baker Woodframe Elevator
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: identity_held assumptive >25m (score 11.1, 28.9m, paired Baker elevators); long footprint includes shed/unloading run, loft windows/loading bay simplified
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Stepped-gable wood-frame elevator with horizontal beams, supply/unloading sheds matches photo form; metal siding pale. Paired relative positions converge but identity risk dominates.
Regression/detail check: Loft windows regular single, beams regular, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity_held assumptive >25m (score 11.1, 28.9m, paired Baker elevators); long footprint includes shed/unloading run, loft windows/loading bay simplified
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged loft windows/loading bay, stepped spout, corrugated ribs and sign band). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
