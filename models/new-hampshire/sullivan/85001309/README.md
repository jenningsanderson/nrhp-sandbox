---
nrhp_ref: 85001309
name: Burford House
state: new-hampshire
county: sullivan
city: Goshen
address: NH 10
gers_id: fa0d8e7e-011e-4e04-ab4a-c715777494ea
overture_version: 2
status: finished
held_reason: null
lon: -72.1478142625
lat: 43.300090175
eave_height_m: 3.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001309
sculpt: sculpt.py
anchor:
  lon: -72.1478142625
  lat: 43.300090175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004761cdb7740952c00b0ff5166aa6454064a25236760952c07b76af496da645401cedb8e1770952c0643a19c16ba645408ed948c8760952c0a10216af68a64540a691e057760952c0069a740069a64540959f54fb740952c0372a81de65a645405fa637ed730952c03710dc9266a64540d6011077750952c05950189469a645404761cdb7740952c00b0ff5166aa64540
  bbox:
  - -72.147942
  - 43.2999838
  - -72.1477006
  - 43.3002102
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 9b3750e9-3eaf-4aa3-ab87-44aadf73783f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001309 — Burford House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: assumptive match (identity_held), awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1843 1.5-story plank, clapboard, brick foundation/central ridge chimney; main 38x24ft 5x3 bays, 6/6 sash louvered blinds, Federal frontispiece 4-pane sidelights/7-panel door/diamond lintel; ell 47x19ft 7x2 bays recessed ~9ft, 2/2 sash, 2 doors; barn S separate. Photo: dark clapboard main right, lower ell centre, white trim/shutters, steep shingle gables.

## Match decision

Chosen fa0d8e7e 192.9m2 dist18.1 score21.9 nearest <=25m assumptive identity_held: complex outline length ~25.2m = main+ell along road, ell front recess modelled 2.7m=9ft; area vs nomination main+ell ~168m2 enlarged/merged. Rejected 99167855 52.6m2 25.0m as barn/fragment (too small for main+ell), 79089cad 163m2 31.8m farther/wrong cluster. Chosen GERS `fa0d8e7e-011e-4e04-ab4a-c715777494ea` v2, score 21.9, dist 18.1 m, area 192.9 m², sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-72.1478142625, 43.300090175), never the NRHP point (-72.14803000299997, 43.299950883000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks (u at 32.1°) with gable roofs per nomination/photo.
2. Openings/features: bay rhythm, doors/windows per Section 7/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, foundation/eave bands, porch/steps/entry surround as documented; lettering not modelled.

Heights eave 3.2 m / total 6.4 m from storey form, nomination dimensions and photo pitch. Mapillary not used — NPS text/photos sufficient. Gaps/inference flagged in match decision.

5. Fix round (stage-5, after HELD judge verdict): shrunk main to nominated 38x24 ft and ell to 47x19 ft (14.3x5.8 m, was 13.8x7.3 m) inside the enlarged footprint, ell now a full regular 7 bays (5 sash + 2 doors); formed the Federal frontispiece with pilasters, 4-pane sidelights, entablature and diamond-lintel roundel (was a plain box); louvered blinds at main sash; chimneys/foundation brick-red (accent swap, sash now trim).

## Judge reviews

# Judge review — 85001309 Burford House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Shrink ell depth/length toward the nominated 47x19 ft and form the Federal frontispiece (sidelights/diamond lintel) instead of a plain box.
footprintProblem: merged

Main 5-bay block with central door, recessed ell with two doors, steep gables and dark clapboard/white trim follow photo.
Ell bay count is short of the documented seven bays and proportions are enlarged to fill the complex outline.
Frontispiece is a crude protruding box; louvered blinds absent.
Nearest complex outline length matches main+ell; area enlarged/merged, identity assumptive.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Identity assumptive on enlarged merged outline; wall colour still light vs dark clapboard photo.
footprintProblem: merged
Main/ell rescaled to nominated 38x24 / 47x19 ft, ell full regular 7 bays (5 sash+2 doors), Federal frontispiece with pilasters/sidelights/diamond roundel, louvered blinds, brick chimneys/foundation.
No window-regularity regression; shrinking inside footprint is correct. Improvement 3.00→3.60.
