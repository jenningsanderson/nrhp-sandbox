---
nrhp_ref: '84002950'
name: Silver City Water Works Building
state: new-mexico
county: grant
city: Silver City
address: Little Walnut Rd.
gers_id: 60122cb4-c716-4fb0-9dc5-90c550120a28
overture_version: 3
status: finished
held_reason: null
lon: -108.27911962
lat: 32.78336458
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002950
sculpt: sculpt.py
anchor:
  lon: -108.27911962
  lat: 32.78336458
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000089168f41dd115bc0207d93a64164404072c3efa6db115bc0a8ead44b426440409bc937dbdc115bc0a4b217c04a644040e7bc6b75de115bc01c45d61a4a64404089168f41dd115bc0207d93a641644040
  bbox:
  - -108.2792028
  - 32.7832535
  - -108.2790315
  - 32.7835312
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
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002950 — Silver City Water Works Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1880s sandstone: 1.5-storey cross-gable engineer's residence attached to 1-storey flat-roof equipment section with raised stone parapet, 2/2 double-hung, arched-top wood lintels, transom doors, shed porch NE corner, wide segmental-arch garage doorway north end, smokestack gone. Photos 1-2 viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `60122cb4-c716-4fb0-9dc5-90c550120a28` v3, score 39.2, dist 0.8 m,
area 272.6 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
Nearest 0.8m, score 39.2; long 29x9m footprint fits residence+works linear plan.
Anchor = footprint ring vertex-mean (-108.27911962, 32.78336458), never the NRHP point
(-108.27906852099994, 32.78325737900008).
Footprint problem: none major; cross-gable simplified.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26×9 m main block on footprint axes
   (u at 270°, front at +v), roof gable_u, plus documented wings where present.
2. Openings/features: 6 front bays, 2 side bays, 2 floor(s), arch openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 4.2 m / total 7.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Works section now low flat roof recessed behind raised stone parapets (no second gable); residence-only cross-gable; wide segmental-arch equipment doorway; works windows widened from slits.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Residence rebuilt as one main gable plus narrower taller front cross-gable projection; tall narrow arched windows, west-end/rear openings added, porch/chimney clarified.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
