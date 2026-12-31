---
nrhp_ref: 82001858
name: Farrington House
state: new-hampshire
county: merrimack
city: Concord
address: 30 S. Main St.
gers_id: 68a97481-c2f2-4f31-8823-3f7e62fc6329
overture_version: 2
status: finished
held_reason: null
lon: -71.5451615
lat: 43.20313675
eave_height_m: 7.6
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001858.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001858.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001858
sculpt: sculpt.py
anchor:
  lon: -71.5451615
  lat: 43.20313675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000097917a4fe5e251c0d7a02fbdfd9945408c4b55dae2e251c0efc8586dfe99454086747808e3e251c0ee940ed6ff994540a4a7c821e2e251c071732a19009a454068757286e2e251c0b1fa230c039a45402cf52c08e5e251c06a4e5e64029a4540490ed8d5e4e251c0fa0e7ee2009a454073a1f2afe5e251c047acc5a7009a454097917a4fe5e251c0d7a02fbdfd994540
  bbox:
  - -71.545269
  - 43.203056
  - -71.545052
  - 43.203218
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 608e3c9a-8b64-4110-ab5b-ff1107b05948
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001858 — Farrington House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; carriage barn (2nd contributing building, NW) not in chosen footprint, not modelled. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

c.1844 Greek Revival double house, 2.5-story flank-gable main block + 2-story ell, formal 5-bay flushboard east facade, paneled corner pilasters, belt course, pedimented central pavilion with sidelit entrance, entablature on banded-ashlar pilasters, upper pavilion balustrade, 6/6+6/9 sash paneled enframements, interior end chimneys corbeled caps, pedimented gable ends, 1930s south enclosed porch, vinyl siding sides/rear. Photo viewed: eastern facade.

## Match decision

Chosen 68a97481 v2 score36.0 dist4.0m area209.7m2; confident (score>=34, margin 11). L footprint: main u-4.1..8.5/v-2.6..7.5, ell SW u-8.4..0/v-7.5..0.5. Rejected 7f7ea875 246.9m2 15m (likely carriage barn/neighbour).
Anchor = footprint ring vertex-mean (-71.5451615, 43.20313675), never the NRHP point
(-71.54501557899994, 43.20318226300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 10.8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

Heights eave 7.6 m / total 10.3 m from nomination form/dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001858 Farrington House
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 4/4/3/4/3 = 3.60
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: 1930s south enclosed porch is a blank solid box; glaze it with windows and deepen the shallow central pavilion.
footprintProblem: complex

Flank-gable 2.5-storey main block plus two-storey ell fills the L footprint; the separate carriage barn is not in the chosen footprint and is omitted, hence complex/3.
Formal five-bay east facade is correct: four sash windows around the pedimented central pavilion, belt course, corner pilasters and sidelit entrance.
Pavilion entablature and upper balustrade are present but the pavilion projects only 0.85m and reads flat against the photo.
Interior end chimneys with caps and white flushboard/dark roof palette match; vinyl-sided elevations are not distinguished.
