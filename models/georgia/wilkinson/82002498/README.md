---
nrhp_ref: '82002498'
name: Elam-Camp House
state: georgia
county: wilkinson
city: Gordon
address: 216 Jackson St.
gers_id: 029cf282-c584-4f40-bb1f-200818321c59
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.3368054
lat: 32.8833328
eave_height_m: 8.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002498
sculpt: sculpt.py
anchor:
  lon: -83.3368054
  lat: 32.8833328
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d5f088658ed554c052fb63100e7140408ea61f798cd554c0c24eb16a107140400b1ef00a8ed554c09c80cb0814714040516859f78fd554c02d2d7eae11714040d5f088658ed554c052fb63100e714040
  bbox:
  - -83.336912
  - 32.8832417
  - -83.3366988
  - 32.8834239
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: ee1e1ab6-433a-4b17-be90-514a73be551a
  judge_agent: bc2448d5-6475-4305-80ff-5a687b6cd1ac
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002498 — Elam-Camp House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

1915 two-story brick Georgian house, full basement, partial wrap-around one-story porch (front + southeast side, brick/concrete pillars, cement floor, part screened), four-over-four, 2/2 windows concrete sills/lintels original shutters, virtually flat roof, two interior chimneys, front door large sidelights plain flat concrete lintel, 12ft ceilings. Photos 1-8 viewed: front/side facing NW, side/rear facing SE, front door facing west (front = east/+u face).

## Match decision

Chosen GERS `029cf282-c584-4f40-bb1f-200818321c59` v2, score 39.4, dist 0.6 m,
area 205.0 m², sources OpenStreetMap, Microsoft ML Buildings. score 39.4, dist 0.6m, margin 8.0 over 25.4m2 shed candidate (rejected by size); 13.5x15.2m incl. porch strips.
Anchor = footprint ring vertex-mean (-83.3368054, 32.8833328), never the NRHP point (-83.33677760999996, 32.883258598000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, quoins/pilasters, chimneys, porch/balcony/steps, clock/oculus/disc details as documented; lettering not modelled.
5. Fix (stage-5, f-ga3): screened wrap porch now dark screened bay + open railed bays between pillars (was solid pale panels); original dark shutters and concrete sill/lintel added to front/side windows; front-door large sidelights + plain flat concrete lintel added; basement band added. Window rhythm/chimney count unchanged.

Heights eave 8.6 m / total 9.0 m. Eave 8.6m/total 9.0m from basement+two 12ft-ceiling floors + photos; Overture height 5.27m noted. Chimneys to 10.0m.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
Mapillary: searched only where NPS photos were not digitized (see evidence); no usable pano coverage found there, otherwise not needed.

## Judge reviews

# Judge review — 82002498 Elam-Camp House

Independent judge (separate from sculptor, j-ga3, cache-ga3), stage-3 candidate render vs nomination Section 7/photos in cache. LOCAL ONLY.
Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: screened wrap porch reads as solid pale panels, and documented shutters plus front-door sidelights are missing
footprintProblem: none

Section 7 + photos 1-3 viewed. Two-story brick Georgian block, virtually flat roof, partial wrap porch front+southeast, two interior chimneys and regular 2/2 rhythm are correct in massing. Porch screen should be dark/open between brick-concrete pillars, not a continuous light wall; front door lacks its large sidelights/flat concrete lintel emphasis, windows lack original shutters and concrete sill/lintel contrast, basement storey is not distinguished. Regression/detail: windows regular, chimneys correct count, no dormers/signage to check.
Pass bar: mean>=3.5, none<3, footprint>=3 (massing/roof, openings/bays, features, materials/color, footprint fit).

## Independent re-judge rj-ga8b-ga1 (stage-5)

Re-judge separate from sculptor/fixer. Section 7 + tranche-cache photos read
(text-only where Photos not digitized, as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and rendered with
pipeline/render_gltf_png.py, compared against evidence and stage-3 render.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit (pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/2/4/3/4 = 3.2
Verdict: HELD
Largest discrepancy: upper side/front walls are sparsely fenestrated (one shuttered window and a slit on the rendered elevation) and the roof is a pitched hip rather than the documented virtually flat roof
footprintProblem: none

Stage-5 verified: screened wrap porch now dark screened bay plus open railed bays between brick/concrete pillars (no longer solid pale panels), original dark shutters with concrete sills/lintels, front-door large sidelights with plain flat concrete lintel, basement band added. Two-story brick Georgian mass, partial wrap porch front+southeast, two interior chimneys and footprint (score 39.4, 0.6 m, porch strips included) fit. Held: window rhythm too sparse versus 2/2 four-over-four photos, brick pale tan, roof slope contradicts 'virtually flat'. Regression vs stage-3: rhythm/chimney count unchanged, shutters regular, no signage/ornament invented (text says virtually none).
