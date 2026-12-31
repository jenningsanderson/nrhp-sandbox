---
nrhp_ref: 77000092
name: Long, William H., Memorial
state: new-hampshire
county: merrimack
city: Hopkinton
address: Main St.
gers_id: ee38db0f-a1e0-4ef7-9798-66ef83fda991
overture_version: 1
status: finished
lon: -71.671444917
lat: 43.191049167
eave_height_m: 9.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000092
sculpt: sculpt.py
anchor:
  lon: -71.671444917
  lat: 43.191049167
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000068507e9cfaea51c0cae02879759845406e0db622fbea51c05aa7806a729845409f2a95a6f7ea51c0c64906257198454034ed07e1f6ea51c02f4a75a675984540a5710399f8ea51c0cff9844776984540d451c4d8f8ea51c0d632bed47498454068507e9cfaea51c0cae0287975984540
  bbox:
  - -71.6715781
  - 43.1909529
  - -71.6713183
  - 43.1911096
publishable: true
held_reason: null
footprint_problem: complex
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
  sculptor_agent: b33a99b8-1099-4ff3-b880-e4c3a750e3f9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000092 — Long, William H., Memorial

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

William H. Long Memorial 1890: 52x35ft Federal Revival 3-story pressed brick, granite trim, granite steps, sandstone pillars/quoins/entablature, semicircular tablet over entrance, Palladian windows at each end, 2nd-story front windows terra-cotta ornament + elliptical window above each, hipped slated/graveled roof originally balustrade. Photo 1 viewed (front+end, oval windows, chimneys).

## Match decision

Identity: confident. Top ee38db0f score36.2 margin13.5, 3.8m, name Hopkinton Historical Society (Long Memorial houses society/library); confident.
Chosen GERS `ee38db0f-a1e0-4ef7-9798-66ef83fda991` v1, score 36.2, dist 3.8 m, area 231.5 m².
Anchor = footprint ring vertex-mean (-71.671444917, 43.191049167), never the NRHP point [-71.67144241699998, 43.19093195900007].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -14°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): main shrunk to documented 52x35 ft (15.8x10.7 m), undocumented rear wing dropped, eave lowered 10.5 to 9.0 m (hip 10.6, chimneys 11.4); end windows rebuilt as tripartite Palladians; quoins, roof balustrade, terra-cotta bands and regular rear windows added. Heights eave 9.0/total 10.6 m.

Heights eave 10.5 m / total 12.0 m from nomination form, stated
dimensions and photo proportion. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (or text-only where noted).

## Judge reviews

# Judge review — 77000092 Long, William H., Memorial
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 3/4/3/3/3 = 3.20
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Shrink main block to documented 52x35 ft (15.8x10.7 m), drop or evidence the rear wing, lower eave, and make end windows true tripartite Palladians.
footprintProblem: complex
Front 5-window second storey with elliptical/disc windows above, centre entrance with columns/entablature/tablet arch and granite steps follow text/photo.
Main block modelled 17.9x10.7 m plus an undocumented 8.8x5 m rear wing; eave 10.5 m/hip to 12 m and chimneys to 13.2 m exceed the photo proportions for the 52 ft building.
End elevations have single tall arches, not Palladian windows; quoins, balustrade and terra-cotta ornament absent.
Pressed-brick/granite palette is right in code though render reads tan; named match is confident but 231.5 m2 footprint vs 169 m2 documented plan indicates complex/merged outline.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Semicircular tablet arch overlaps the centre second-storey window; hip roof reads very flat and balustrade omits the rear.
footprintProblem: complex
Main block shrunk to documented 52x35 ft, undocumented rear wing dropped, eave lowered, and end windows rebuilt as tripartite Palladians.
Quoins, terra-cotta bands, elliptical windows, balustrade and regular rear windows restore documented features. Improvement from prior 3.20; tablet/window overlap is the one regression.
