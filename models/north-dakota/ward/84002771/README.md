---
nrhp_ref: '84002771'
name: Carr, Andrew, Sr., House
state: north-dakota
county: Ward
city: Minot
address: 510 4th Ave., NW
gers_id: 4e45d564-741c-4fe6-9d9f-649e198d9894
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Rectangular side
  bays/porch balustrade fixed; Palladian gable windows and denticulated hoods still small.
lon: -101.30254049999999
lat: 48.24028275
eave_height_m: 7.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002771
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Rectangular side
    bays/porch balustrade fixed; Palladian gable windows and denticulated hoods still small.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -101.30254049999999
  lat: 48.24028275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009b70afcc5b5359c05da45016be1e4840b3b27dc85b5359c0b9a81611c51e4840fa2af9d85d5359c089247a19c51e4840e2e82add5d5359c05da45016be1e48409b70afcc5b5359c05da45016be1e4840
  bbox:
  - -101.302604
  - 48.240176
  - -101.302477
  - 48.24039
publishable: false
---

# 84002771 — Carr, Andrew, Sr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Andrew Carr Sr House 1903-06 2.5-story elongated rectangle gable roof N-S axis, pair 2-story bays centered side elevations west bay pierces roofline gabled dormer, 1-story open porch full south facade wraps SE corner to east bay, hip-roofed north entry, rough-cut granite foundation, asbestos shingles over clapboard asphalt roof, art/stained/beveled glass, fully pedimented gables Palladian facade-gable windows denticulated hoods, fluted porch pillars turned balustrades. Carriage house excluded. Section 7 read; Photos PDF fetched.

Chosen GERS `4e45d564-741c-4fe6-9d9f-649e198d9894` v2, score 6.7, dist 33.3m,
area 222.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned: elongated 220m2 10x24m footprint at 510 4th Ave NW matches N-S rectangle; held.
Status: held pending judge. Held: reassignment by elongated plan/address (dist 33m), held.
Anchor = footprint ring vertex-mean (-101.30254049999999, 48.24028275), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.2m, total 11.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Two-story side bays, Palladian gable windows, denticulated hoods and wrap porch balustrade weak; bay renders as fluted drum. Stage-5 fix: clapboard colour via baseColorFactor, rectangular two-storey side bays with gabled caps replacing fluted drums, Palladian gable windows, denticulated hood brackets, wrap porch balustrade and granite foundation band. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
