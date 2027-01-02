---
nrhp_ref: '95000190'
name: Snugs, Isaiah Wilson, House, and Marks House
state: north-carolina
county: stanly
city: Albemarle
address: 112 N. Third St.
gers_id: fba60030-a4a3-448c-9bbb-0f33c96314ff
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: named-footprint reassignment, point-in rejected;
  Marks House not modelled'
lon: -80.19603138
lat: 35.35075685
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000190
  substitute_evidence: https://stanlycountync.gov/588/Snuggs-House
sculpt: sculpt.py
anchor:
  lon: -80.19603138
  lat: 35.35075685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000426ed0a88a0c54c02a03626de7ac41409af27c618d0c54c0f579d67fe7ac414035ce4b6a8d0c54c097f3d60ae4ac4140c5bf19468b0c54c0b53a94fce3ac414071c1be428b0c54c0140f8354e5ac4140bfebd8ad8a0c54c0c0102851e5ac4140426ed0a88a0c54c02a03626de7ac4140
  bbox:
  - -80.1961313
  - 35.3507076
  - -80.1959631
  - 35.3508148
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity held: named-footprint reassignment, point-in
    rejected; Marks House not modelled'
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000190 — Snugs, Isaiah Wilson, House, and Marks House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Isaiah Wilson Snuggs House: two-story three-bay frame dwelling (1852 log core, second story mid-1880s), two-room kitchen/dining ell, c.1874-replica front porch built 1975; Freeman-Marks House behind it is second contributing house, not modelled in this footprint. NPS PDFs not digitized; county museum + web extracts read, no photo viewed; west front inferred (faces N Third St).
Substitute evidence cited: https://stanlycountync.gov/588/Snuggs-House (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `fba60030-a4a3-448c-9bbb-0f33c96314ff` v4, score 9.9, dist 30.1 m,
area 162.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Rejected point-in-footprint 230.3m2 north (score 90) as wrong building: Overture names this 162.0m2 footprint 'Snuggs House' and adjacent 83.7m2 'Freeman-Marks House' behind it, matching documented two-house lot. Name convergence overrides erroneous NRHP point 30.1m north.
Anchor = footprint ring vertex-mean (-80.19603138, 35.35075685), never the NRHP point [-80.19593633599999, 35.35108298000006].
Identity: identity held: named-footprint reassignment, point-in rejected; Marks House not modelled.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-9, 6.2, -5.4, 6.4, 6.2, 'gable_u', 8.8)] on u-axis at 0°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.

Palette wall [0.94, 0.92, 0.85, 1], roof [0.36, 0.36, 0.38, 1], accent [0.58, 0.37, 0.3, 1], texture wood.
Heights eave 6.2 m / total 9.4 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 95000190 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 2.5/3/2.5/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Two contributing houses are in the listing but only Snuggs House is modelled (Freeman-Marks House behind it omitted), and within Snuggs the main block and two-room kitchen/dining ell are merged into one undifferentiated gabled block.
footprintProblem: one-of-several

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Name convergence ('Snuggs House' footprint, 162.0 m2) convincingly overrides the erroneous NRHP point, and 3-bay x 2 front + replica porch are present, but centre door overlaps centre ground window, side/rear elevations are half-token, chimneys are inferred, roof axis (front-gable) is unverified, and no photo was viewed. Rect 179 m2 vs 162 m2 footprint.

## Regression / detail check
Windows regular; porch columns/steps fine. Silhouette lacks ell break and second house — model both houses or explicitly scope as one-of-several in index; verify front orientation/roof from museum photos.
