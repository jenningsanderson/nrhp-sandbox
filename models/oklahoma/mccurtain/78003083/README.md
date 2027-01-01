---
nrhp_ref: '78003083'
name: Barnes-Steverson House
state: oklahoma
county: mccurtain
city: Idabel
address: 3 Adams St., SE
gers_id: d77215a3-1140-42bd-881a-edab626d2512
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.8234691
lat: 33.8938273
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003083
sculpt: sculpt.py
anchor:
  lon: -94.8234691
  lat: 33.8938273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d39a8b64b4b457c0c69cb17966f240404057b66ab2b457c090e5136866f240400aa01859b2b457c0e7ea22e06bf24040f7fd405eb4b457c0b16197f26bf2404050189469b4b457c0c520b07268f24040f7fd405eb4b457c03061d97168f24040d39a8b64b4b457c0c69cb17966f24040
  bbox:
  - -94.8235115
  - 33.8937502
  - -94.8233855
  - 33.8939193
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003083 — Barnes-Steverson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1911-12 Barnes-Steverson (Stevenson) house, wood over concrete/brick basement, neo-romantic Greek Revival, two circular towers at front corners, balustraded veranda wrapping north/east with column-supported second-floor balcony under extended north gable, screened rear porch, leaded-glass windows, full attic. Photos front north/rear south viewed.

## Match decision

Chosen GERS `d77215a3-1140-42bd-881a-edab626d2512` v4, score 30.4, dist 9.6 m,
area 208.7 m², sources Microsoft ML Buildings. nearest 9.6m score30.4 area209m2 18.5x11.4m; assumptive <=25m on Adams St, identity_held.
Anchor = footprint ring vertex-mean (-94.8234691, 33.8938273), never the NRHP point
(-94.82328186099994, 33.89388525800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.5×11.4 m block on footprint axes
   (u at 0°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): wrapped veranda/balcony to east side with columns and balustrades, enlarged circular front towers, added basement band; assumptive identity remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 7.0 m / total 10.2 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 78003083 Barnes-Steverson House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: assumptive identity (score 30.4, 9.6m, identity_held) and balustraded veranda/second-floor balcony wrapping north/east barely read; circular front towers are small caps
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story house mass with corner towers and gabled roof is present, leaded windows coded, but Greek Revival veranda/balcony, screened rear porch and basement do not read in render. Identity risk plus weak signature features.
Regression/detail check: Windows regular, tower caps present not spires, no spurious dormers; veranda silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: assumptive identity (score 30.4, 9.6m, identity_held) and balustraded veranda/second-floor balcony wrapping north/east barely read; circular front towers are small caps
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (wrapped veranda/balcony to east side with columns and balustrades, enlarged circular front towers, added basement band; assumptive). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
