---
nrhp_ref: '72001464'
name: Wheelock Church
state: oklahoma
county: mccurtain
city: Millerton
address: 2 mi. NE of Millerton
gers_id: ba9e5bf1-27ef-46dc-b38d-a8d41c5f8b7d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.99041113
lat: 33.99039337
eave_height_m: 4.6
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001464
sculpt: sculpt.py
anchor:
  lon: -94.99041113
  lat: 33.99039337
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005649641f64bf57c08860c1a2c7fe404002ec489a64bf57c0fbcbeec9c3fe4040e0c215ab61bf57c013cc3dc9c2fe4040fe7f9c3061bf57c00ba139a1c6fe40405649641f64bf57c08860c1a2c7fe4040
  bbox:
  - -94.9905153
  - 33.9903194
  - -94.990307
  - 33.9904674
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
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

# 72001464 — Wheelock Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1846 stone Wheelock Mission Church, approx 40x50 ft, 20-inch hand-chiseled stone walls, deeply recessed tall windows, plain west front entrance, wooden steeple approx 35 ft over front, vaulted ceiling/balcony inside. Photo viewed: gable roof, 4 tall side windows, louvered gable vent.

## Match decision

Chosen GERS `ba9e5bf1-27ef-46dc-b38d-a8d41c5f8b7d` v4, score 19.1, dist 20.9 m,
area 223.5 m², sources Microsoft ML Buildings. nearest 20.9m score19.1, 224m2 16.9x13.3m fits 40x50ft church; assumptive <=25m, identity_held.
Anchor = footprint ring vertex-mean (-94.99041113, 33.99039337), never the NRHP point
(-94.99050942199995, 33.99065557500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2×15.2 m block on footprint axes
   (u at -12°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): broadened/raised steeple, enlarged tall arched side windows, darkened stone, added louvered gable/steeple vents and foundation band; assumptive identity remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 4.6 m / total 10.7 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 72001464 Wheelock Church
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: assumptive nearest footprint (score 19.1, 20.9m, identity_held) and wooden steeple renders as a small pyramid cap; tall deeply recessed side windows are few/small
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Stone gabled church mass approx 40x50ft and front steeple position match photo, but hand-chiseled stone renders pale blank, louvered gable vent and four tall side windows do not read clearly. Identity risk dominates.
Regression/detail check: Windows regular, steeple present (not spire/statue confusion) but underscaled; no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: assumptive nearest footprint (score 19.1, 20.9m, identity_held) and wooden steeple renders as a small pyramid cap; tall deeply recessed side windows are few/small
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (broadened/raised steeple, enlarged tall arched side windows, darkened stone, added louvered gable/steeple vents and foundation band; assumptive). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
