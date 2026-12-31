---
nrhp_ref: '83002088'
name: Monhollow Artificial Stone House
state: oklahoma
county: harper
city: Buffalo
address: Off US 183
gers_id: b0bf6dd0-6b43-4ed2-a550-7a0d3616fd4f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held assumptive; footprint complex
  incl carport
lon: -99.62819425
lat: 36.8261088
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002088
sculpt: sculpt.py
anchor:
  lon: -99.62819425
  lat: 36.8261088
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008c92a17433e858c05bac4d08c2694240f711ae3635e858c05bac4d08c2694240f711ae3635e858c0b94379d5b96942408c92a17433e858c0b94379d5b96942408c92a17433e858c05bac4d08c2694240
  bbox:
  - -99.6282479
  - 36.8259837
  - -99.6281406
  - 36.8262339
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held assumptive; footprint complex
    incl carport
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002088 — Monhollow Artificial Stone House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1911 one-story pressed concrete-block farmhouse, approx 50x40 ft, octagon appearance from angled front corners, hipped roof with flat top (central chimney removed), mansard-like porch roof wrapping all but back, grooved concrete columns on square plinths, rough-cut quoining, oval-light entries, enclosed south rear kitchen with small gable/chimney, metal carport south rear; photos show wide wraparound porch, pale block walls.

## Match decision

Chosen GERS `b0bf6dd0-6b43-4ed2-a550-7a0d3616fd4f` v2, score 32.3, dist 7.7 m,
area 264.4 m², sources OpenStreetMap, Microsoft ML Buildings.
nearest 7.7 m, score 32.3, footprint 27.7x9.6 m long/narrow incl porch+carport vs house 15.2x12.2 m; assumptive, complex footprint; identity_held.
Anchor = footprint ring vertex-mean (-99.62819425, 36.8261088), never the NRHP point
(-99.62833420699997, 36.826198290000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.7×9.6 m block (centre offset 0.0,0.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.6 m / total 6.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): angled octagon corners, grooved columns on plinths, oval-light entries. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 83002088 Monhollow Artificial Stone House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: complex long/narrow footprint 27.7x9.6m incl porch+carport vs 50x40ft house; octagon angled corners, grooved porch columns/plinths and oval-light entries barely read
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Hipped flat-top roof and wraparound porch roof are suggested, pale block walls close, but carport/rear kitchen mass dominates one end and quoining/columns lost. Identity_held assumptive score 32.3.
Regression/detail check: Openings regular sparse, rear chimney present, no spurious dormers/spire; porch column silhouette weak.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2/2.5/3/2 = 2.30
Verdict: HELD
Largest discrepancy: complex long/narrow footprint 27.7x9.6m incl porch+carport vs 50x40ft house; octagon angled corners, grooved porch columns/plinths and oval-light entries barely read
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (angled octagon corners, grooved columns on plinths, oval-light entries). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
