---
nrhp_ref: '88000518'
name: Soliz--Baca House
state: new-mexico
county: grant
city: Dwyer
address: SE of NM 61 and S of Eby Ranch Rd.
gers_id: 8a5966b8-283d-4f6d-af7c-ea5a0d6eef68
overture_version: 4
status: finished
held_reason: null
lon: -107.87145681
lat: 32.62442896
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000518
sculpt: sculpt.py
anchor:
  lon: -107.87145681
  lat: 32.62442896
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002f63af1cc6f75ac0a0275426eb4f4040e871ce3ec5f75ac0b15efbb8ec4f4040e915aaf6c4f75ac09f97e546ec4f40406c843419c4f75ac0864fdfd7ed4f4040831cefe9c5f75ac02ce400b0f04f40400b2b700dc7f75ac0e56b859fee4f40401df521b9c6f75ac0092efb1aee4f40408e098c50c7f75ac0ec76ac08ed4f40402f63af1cc6f75ac0a0275426eb4f4040
  bbox:
  - -107.8715402
  - 32.6243637
  - -107.8713439
  - 32.6245327
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000518 — Soliz--Baca House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

L-shaped stuccoed adobe, corrugated metal gable roofs, 2/2 double-hung, single door, porch in the L; stone/adobe outbuilding + former school garage separate (not modelled). Photo 67 viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `8a5966b8-283d-4f6d-af7c-ea5a0d6eef68` v4, score 30.6, dist 9.4 m,
area 173.6 m², sources Microsoft ML Buildings, Overture name None.
Nearest 9.4m score 30.6 assumptive; clear nearest, 174m2 fits L house.
Anchor = footprint ring vertex-mean (-107.87145681, 32.62442896), never the NRHP point
(-107.87126078299997, 32.624490012000024).
Footprint problem: assumptive match; L approximated with rear wing.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×12 m main block on footprint axes
   (u at 45°, front at +v), roof gable_u, plus documented wings where present.
2. Openings/features: 5 front bays, 3 side bays, 1 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 3.4 m / total 5.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Roof pitches shallowed (total 5.4->4.55 m, rear leg lowered); stucco lightened; porch-in-the-L given sloped shed roof and door onto porch; more 2/2 windows.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

True L plan: west front leg + lower east rear leg, porch shed spanning the open notch with door onto it, rear leg windows added, eaves separated.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
