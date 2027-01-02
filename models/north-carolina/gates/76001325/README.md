---
nrhp_ref: '76001325'
name: Gates County Courthouse
state: north-carolina
county: gates
city: Gatesville
address: Court St.
gers_id: 8c6b89fc-c975-4c2a-9cc3-7091fa5fd030
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: named-footprint reassignment, church nearest
  rejected'
lon: -76.75306252
lat: 36.40361903
eave_height_m: 7.0
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001325
  substitute_evidence: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/76001325.pdf
sculpt: sculpt.py
anchor:
  lon: -76.75306252
  lat: 36.40361903
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000c15dac5e343053c04be5ed08a733424086a11f57343053c02fbe0dd6a4334240951c661e2f3053c029e73004a5334240d0d8f2252f3053c0dacde737a73342402963d751303053c04b13002da7334240e7b86466303053c0cb4f0537ad3342402e4e21fc303053c0b9122631ad33424058cdcefd303053c05a9423aead3342404ba07719343053c02ae27492ad33424062e24515343053c0e9b06774ac33424045847f11343053c00ebb945fab33424087318e36333053c049772167ab33424010b97427333053c0da9fd513a7334240c15dac5e343053c04be5ed08a7334240
  bbox:
  - -76.7531964
  - 36.4034679
  - -76.7528759
  - 36.4037378
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: named-footprint reassignment, church
    nearest rejected'
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001325 — Gates County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1836 two-story T-shaped seven-bay Federal brick courthouse, stuccoed/rusticated masonry (1904), modillion cornice, projecting three-bay central pavilion, no porch, large fanlight with radiating muntins, central double door, 1904 cast-iron balcony to second-story door, 6/6 first and 9/9 second sash in pavilion, rear central ell + 1940 rear addition. NPS PDFs not digitized; NARA nomination text extract read, no photo viewed.
Substitute evidence cited: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/76001325.pdf (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `8c6b89fc-c975-4c2a-9cc3-7091fa5fd030` v2, score 39.5, dist 73.9 m,
area 587.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Rejected nearest Gatesville Baptist Church (13.5m, score 51.5, wrong building by name). Chosen named 'Gates County Court House' 73.9m, score 39.5, name-sim 0.98, 587.5m2 T-plan (south crosspiece + north ell) fitting nomination; larger 1327m2 named footprint to south rejected as modern complex/oversize.
Anchor = footprint ring vertex-mean (-76.75306252, 36.40361903), never the NRHP point [-76.75357186299993, 36.40431899600003].
Identity: identity held: named-footprint reassignment, church nearest rejected.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-12, 16.6, -16.5, -8.8, 7.0, 'gable_u', 9.8), (-5.3, 10, -8.8, 12.9, 7.0, 'gable_v', 9.8)] on u-axis at 0°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.

Palette wall [0.88, 0.84, 0.76, 1], roof [0.4, 0.4, 0.42, 1], accent [0.55, 0.42, 0.34, 1], texture stucco.
Heights eave 7.0 m / total 9.9 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 76001325 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 2/2/2.5/3.5/2 = 2.40
Verdict: HELD
Largest discrepancy: Model badly underfills the named T-plan footprint (rect union ~434 m2 vs 587.5 m2): the front block is only 7.7 m deep and the projecting three-bay pavilion is a floating box at 6.9-9.9 m with no full-height projection, so the seven-bay Federal facade does not exist as modelled.
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Front openings are incoherent: 5 lower + 6 upper windows plus three ground doors and an upper door all on one wall, centre doors overlapping windows, fanlight disc floating on the pavilion box at 7.6-9.6 m rather than over the central double door. Stucco/rusticated palette and modillion band/balcony attempt are creditable; name match (0.98) makes identity strong despite 73.9 m point offset — the footprint is right, the sculpt does not fill it.

## Regression / detail check
Window regularity fails on the front (overlapping doors/windows = regression-class defect); silhouette pavilion/balcony/fanlight are misplaced. Rebuild front block depth, full-height pavilion, 7-bay rhythm, single central double door + fanlight + balcony door alignment.
