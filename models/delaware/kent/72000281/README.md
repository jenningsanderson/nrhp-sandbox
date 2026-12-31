---
nrhp_ref: '72000281'
name: Barratt's Chapel
state: delaware
county: kent
city: Frederica
address: N of Frederica on U.S. 113
gers_id: 1edb9942-51fa-4575-87ab-14edbd470dc7
overture_version: 4
status: finished
lon: -75.45913625
lat: 39.024665825
eave_height_m: 6.5
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000281
anchor:
  lon: -75.45913625
  lat: 39.024665825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e0a8705f62dd52c0a86851442b834340afa8d26064dd52c01bce46f8288343405c6b949a62dd52c0bdeb223b258343408d6b329960dd52c0e045048827834340e0a8705f62dd52c0a86851442b834340
  bbox:
  - -75.4592516
  - 39.0245737
  - -75.4590209
  - 39.0247579
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: f90b8faf-38c8-410f-81cb-2cd05c0abb90
  judge_agent: 0ecbda97-325c-48ea-8913-30a14f70f219
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000281 — Barratt's Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1-4 viewed (south facade, SW view). Sec.7: 'two-story brick meeting house with a west gable-end frontage'; south wall Flemish bond glazed headers, center double door flanked by two windows, three second-story gallery windows; west front unglazed Flemish bond with glazed-brick diaper patterns in attic story, two belt courses, three first-floor doors, three second-story windows, attic window cut into diaper design; north wall common bond, three windows each story; east gable stucco with off-center chancel doorway; solid shutters first floor, louvered above; elaborately moulded box cornices north/south returning onto gable ends. Scharf quoted: 42 by 48 feet, two stories.

MATCH: Top candidate point-in-footprint, score 90, dist 0, area 206.4 m2 (15.7x13.1 m vs quoted 14.6x12.8 m - ML slightly oversize). Second candidate 9.5 m north (259.9 m2, irregular) is the later museum/vestry complex, rejected. Long axis runs NE-SW in footprint; west gable modelled at the SW (u-min) end, south facade on v-min side. Anchor unverified.

Identity confidence: confident (point-in-footprint, plan size fits). Chosen GERS 1edb9942-51fa-4575-87ab-14edbd470dc7 v4,
score 90.0, dist 0.0 m, area 206.4 m2,
Overture height None, sources ['Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.45918635999999, 39.02472256000004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.45913625, 39.024665825), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.5 m, total 10.3 m. Eave 6.5 m, ridge 10.3 m (two-story meeting house + attic gable; Photos south/SW proportions; nomination quotes 42x48 ft plan). No Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge — 72000281 Barratt's Chapel (Kent, DE)
Separate critical judge (KJ1 retry), did not sculpt. Evidence: README+sculpt.py, cache-K2 nomination Text/Photos (south facade + SW view viewed), fresh render of candidate.gltf.
Final scores: 4.0/4.5/4.0/3.5/3.5 = 3.90
Verdict: PASS
Largest discrepancy: West-gable glazed-brick diaper work reduced to sparse small dark squares vs three tall diamond motifs flanking/above the attic window in the SW photo.
footprintProblem: too-big
Identity: confident — NRHP point in footprint, 42x48 ft plan approximately matched, west gable front + south center double door as photographed; later museum/vestry candidate correctly rejected.
Justification: Massing/roof 4.0 — 2-story brick meeting house, steep gable, correct proportions. Openings/bays 4.5 — south 2+door/3, west 3 doors/3 windows/attic window, north 3+3, east off-center chancel door all per Section 7, regular rhythm. Features 4.0 — two west belt courses, box cornice, shutters, stucco east gable, small east-ridge stack visible in south photo; diaper pattern only token (above). Materials/color 3.5 — brick + pale east stucco, but south wall's pale stucco wash in photos not shown. Footprint fit 3.5 — ML rectangle ~1 m oversize each way vs quoted 42x48 ft (15.7x13.1 m modelled), hence too-big, still >=3. No regression/irregular openings; silhouette (gable, attic window, stack) correct.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
