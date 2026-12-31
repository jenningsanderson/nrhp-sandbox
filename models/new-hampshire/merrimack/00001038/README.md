---
nrhp_ref: 00001038
name: Robie's Country Store
state: new-hampshire
county: merrimack
city: Hooksett
address: 8 Riverside St.
gers_id: 817f950d-6391-475d-bd2b-799433bb6888
overture_version: 5
status: finished
lon: -71.4641374
lat: 43.0964485
eave_height_m: 5.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001038.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001038.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001038
sculpt: sculpt.py
anchor:
  lon: -71.4641374
  lat: 43.0964485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ec27ad09b3dd51c05a8121ab5b8c4540629a8ea5b4dd51c0eff8403c5c8c454026659cd0b5dd51c034be2f2e558c4540b0f2ba34b4dd51c00a87399c548c4540ec27ad09b3dd51c05a8121ab5b8c4540
  bbox:
  - -71.4642221
  - 43.0963321
  - -71.4640526
  - 43.0965648
publishable: true
held_reason: null
footprint_problem: unsure-match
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
  sculptor_agent: 82f003b5-58c0-47ff-8a6a-9da2d04a24b0
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001038 — Robie's Country Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.
Identity: assumptive (name+dimensions; NRHP point 203m off).

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1907 Late Victorian Boomtown store, 1.5-story clapboard gable block, facade 24'4in wide, west elevation 82'7in (main 64'7in + 24ft south storage shed), red clapboards/white trim/light-green asphalt roof, three-bay storefront with recessed porch/vestibule flanked by divided plate-glass display windows with transoms, two 1/1 second-story windows, bracketed/dentiled cornice, sign entablature 'Geo. A. Robie & Son', west one-story hipped bay (1x2 bays), brick stove chimney off ridge, loading dock south of bay. Photos viewed (front/west).

## Match decision

Chosen GERS `817f950d-6391-475d-bd2b-799433bb6888` v5, score 15.3, dist 203.4 m,
area 199.1 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED to named candidate 817f950d 'The Robie Store' 199.1m2, 8.2x24.5m, matching nomination 7.42m facade x ~25.2m length, despite 203.4m from NRHP point (point misplaced north near municipal/fire buildings). REJECTED top d3974477 (335m2, 14.1m) and 911f7845/5b0cb6dc/1838ba47 near point: wrong size/identity, municipal/fire/commercial neighbours, none named Robie or 8x25m store plan. identity_held: assumptive by name+dimensions convergence.
Anchor = footprint ring vertex-mean (-71.4641374, 43.0964485), never the NRHP point
(-71.46581775499999, 43.09794749500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -13.7°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/sign/semaphore as documented; lettering not modelled.

Heights eave 5.2 m / total 7.8 m. Eave 5.2m/main ridge 7.0m/falsefront total 7.8m from 1.5-story + two-story facade form and photo proportion; footprint 8.2x24.5m.
Unseen elevations follow the documented rhythm; merged-footprint subdivisions
and assumptive identity are flagged above. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 00001038 Robie's Country Store
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 4/4/3/4/3 = 3.60
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: West hipped bay is a 0.4m sliver and recessed storefront porch is absent; deepen bay, recess centre entry, make chimney brick not black.
footprintProblem: unsure-match
Falsefront, sign band, bracket cornice, display windows and two upper 1/1 windows match photo/Section 7; red clapboard/green roof palette correct.
Main+shed lengths root well in named 8.2x24.5m footprint, but facade is wider than documented 24'4in and identity remains assumptive by name+dimensions (NRHP point 203m off).
Window rhythm is regular; loading-dock pent roof present. Detail pass: chimney uses black accent, bay/porch simplification is main silhouette loss.
