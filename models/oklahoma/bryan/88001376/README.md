---
nrhp_ref: '88001376'
name: Caddo Community Building
state: oklahoma
county: bryan
city: Caddo
address: E. Buffalo St.
gers_id: b38f1da2-d31d-4ce1-92b8-c5c070c6aea6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held assumptive size-convergence
lon: -96.26216999
lat: 34.1259333
eave_height_m: 4.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001376.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001376.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001376
sculpt: sculpt.py
anchor:
  lon: -96.26216999
  lat: 34.1259333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004807dad3c41058c06c89a6fd201041401c7920b2c81058c071f8eea0231041408757edf5c91058c0dfc0898d1e1041401749bbd1c71058c092fb67171d104140db190170c71058c0a937fe9f1e104140acc612d6c61058c0fcab22371e1041405e85ef58c71058c075722b291c1041405f155e38c61058c06954e0641b1041404807dad3c41058c06c89a6fd20104140
  bbox:
  - -96.2623267
  - 34.125836
  - -96.2620134
  - 34.1260873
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
    iteration continues; awaiting judge; identity_held assumptive size-convergence
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001376 — Caddo Community Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1936 WPA Caddo Community Building single-story essentially rectangular 58x71 ft with offsets, rusticated coursed native sandstone, intersecting gable roofs with valleys, wood sash windows by twos concrete sills/lintels, front entry covered by roof extension, ramp; photos show stone gabled front, paired windows, cross-gable wing.

## Match decision

Chosen GERS `b38f1da2-d31d-4ce1-92b8-c5c070c6aea6` v4, score 29.5, dist 10.5 m,
area 428.5 m², sources Microsoft ML Buildings.
nearest 10.5 m score 29.5, footprint 20.5x23.5 m area 428 m2 vs nomination 17.7x21.6 m 382 m2 - best size convergence among three near-ties (862/666 m2 rejected); assumptive identity_held.
Anchor = footprint ring vertex-mean (-96.26216999, 34.1259333), never the NRHP point
(-96.26212701099996, 34.12574413800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.5×23.5 m block (centre offset 2.79,1.54 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.2 m / total 6.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): darker rusticated sandstone, entry roof extension, ramp. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 88001376 Caddo Community Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: assumptive identity among near-ties (score 29.5, 10.5m, identity_held); rusticated sandstone renders pale and entry roof extension/ramp barely read
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Intersecting gable roofs with valleys, stone walls and paired sash windows match photos in form; footprint size convergence best among candidates. Identity risk dominates.
Regression/detail check: Paired windows regular, cross-gable silhouette correct, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: assumptive identity among near-ties (score 29.5, 10.5m, identity_held); rusticated sandstone renders pale and entry roof extension/ramp barely read
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (darker rusticated sandstone, entry roof extension, ramp). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
