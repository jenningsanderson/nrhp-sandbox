---
nrhp_ref: '11000621'
name: Reid's Grove School
state: north-carolina
county: gates
city: Gatesville
address: 931 Main St.
gers_id: a4e340a4-3de1-4d4c-aa08-a66fa9da827a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest <=25m on Main St/NC37; identity held
lon: -76.75763526
lat: 36.41836922
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000621
  substitute_evidence: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/11000621.pdf
sculpt: sculpt.py
anchor:
  lon: -76.75763526
  lat: 36.41836922
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000733d1b037c3053c0fecb5aaf8e3542403293a8177c3053c0635d818d9035424037644d767d3053c00f311466903542407e2ab8697d3053c0ab9fed878e354240787e51827e3053c06ab05f668e35424096dc17867e3053c0110f72288d354240e30396b77e3053c0b80b282f8d3542403cf0d69e7e3053c05f84df3c8b354240e9ac60657e3053c05f84df3c8b354240bf44bc757e3053c0c5f363dd89354240cd71135a7b3053c0b9e985f1893542407385d2727b3053c077da1a118c3542404371c79b7c3053c0d0dd640a8c354240314bf1a77c3053c0822678f98c3542400257c38f7b3053c029232e008d3542409744acb47b3053c0fecb5aaf8e354240733d1b037c3053c0fecb5aaf8e354240
  bbox:
  - -76.7577342
  - 36.4182698
  - -76.7575288
  - 36.4184739
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest <=25m on Main St/NC37; identity held
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000621 — Reid's Grove School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1927 Rosenwald school: one-story side-gable frame school with prominent projecting single-bay gabled wing; vinyl siding, asphalt roof, brick/concrete foundation (NARA nomination text extract). NPS PDFs not digitized; no photo viewed, window rhythm inferred from Rosenwald type + footprint wing.
Substitute evidence cited: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/11000621.pdf (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `a4e340a4-3de1-4d4c-aa08-a66fa9da827a` v2, score 19.0, dist 21.0 m,
area 293.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest 21.0m, score 19.0, 293.2m2, footprint plan (main block + projecting wing) matches documented form; 203m2 neighbour rejected (no wing).
Anchor = footprint ring vertex-mean (-76.75763526, 36.41836922), never the NRHP point [-76.75795681199997, 36.41827155000004].
Identity: assumptive nearest <=25m on Main St/NC37; identity held.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-8.6, 9.2, -10.8, -0.4, 3.9, 'gable_u', 6.4), (-2, 5.6, -0.4, 11.4, 3.9, 'gable_v', 6.6)] on u-axis at 0°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.

Palette wall [0.92, 0.91, 0.86, 1], roof [0.3, 0.3, 0.32, 1], accent [0.2, 0.25, 0.3, 1], texture wood.
Heights eave 3.9 m / total 6.6 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 11000621 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 3.5/2.5/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Entrance is placed on the main block opposite the projecting gabled wing, with an invented entry hood — for a Rosenwald school the projecting wing is the identity feature and likely entry/front, so front/back may be flipped; identity is assumptive nearest (21.0 m, score 19.0), no photo viewed.
footprintProblem: unsure-match

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Main + wing cross-gable massing fits footprint well (rects ~275 m2 vs 293.2 m2) and vinyl/asphalt palette follows the NARA extract, but Rosenwald grouped classroom windows are reduced to evenly punched singles, wing end has one window, and chimney/hood/band are inferred detail.

## Regression / detail check
Windows regular but type-wrong; silhouette wing is correct in plan. Verify orientation, entry and window grouping from the Rosenwald nomination plan/photos before any pass.
