---
nrhp_ref: '73001924'
name: Durham, E. A., House
state: west-virginia
county: tyler
city: Sistersville
address: 110 Chelsea St.
gers_id: 34f1bac3-916f-4046-be06-7077880a506a
overture_version: 4
status: finished
held_reason: null
lon: -81.0004007
lat: 39.55167326666667
eave_height_m: 7.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001924
anchor:
  lon: -81.0004007
  lat: 39.55167326666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b4d3c55c084054c02d95b7239cc6434008c14fc1064054c00b3bd6d699c64340216816b2044054c0c1c41f459dc64340f1982611064054c06d4ac33a9fc643401ad01ca3064054c0d3437e479ec64340f7b182df064054c04a18bc9e9ec64340b4d3c55c084054c02d95b7239cc64340
  bbox:
  - -81.0005104
  - 39.5515698
  - -81.0002866
  - 39.5517343
publishable: true
footprint_problem: assumptive
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001924 — Durham, E. A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

1921 Durham House Italian Villa, pale stone+stucco, low pitched green tile roofs, carved Quattrocento stone panels, two loggie open porch + sun room, Ionic stone columns, pediment front entry, porch balustrades, carved shields/della robbia panels, iron grille doors/2nd balconies, scrolled eaves, Italian tile porches, 20 rooms. Photo viewed: pale stucco villa, green tile hip roofs, central pedimented entry porch, loggia right, chimneys, varied windows.

## Match decision

Top score 36.4 dist 3.6 m, 173.7 m2, 15.9x11.5 m frame, margin 15. Accepted provisional.
Anchor = footprint ring vertex-mean (-81.0004007, 39.55167326666667),
never the NRHP point [-81.00041182299998, 39.55174739600005]. Footprint 173.7 m2,
dist 3.6 m, score 36.4, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.8 m, total 10.4 m. Eave 7.8/total 10.4 from 2.5 stories+low tile roofs/photo; Overture height 2.78 implausible, not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

## Stage-5 fix (held pending re-judge)

Front identity detail added: carved shield/della-robbia panels (trim frame, accent inset, shield disc) on front elevations, pedimented entry with entablature, stepped pediment and Ionic capitals, iron grille over entry door, arched open-porch loggia with balustrade and sun-room arch surrounds. Floating balcony rail given a real slab+brackets clear of sun-room loggia. Rear windows moved onto actual stepped wall planes (split at u=1.5, diagonal segment removed), side/rear rhythm varied and labelled inference. Texture changed siding to stucco (pale stone+stucco). Chimneys capped at TOTAL 10.9 m.

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-5.gltf` == `candidate.gltf`, rebuild verified no-arg.

## Stage-6 fix (held pending re-judge)

Carved shield/della-robbia panel regression fixed: panels moved/resized into clear wall between front windows, carved-panel identity (trim frame, accent inset, shield disc) retained. Stage-5 panel at u=2.85 (over the right-wing upper window at u=2.93) moved to u=4.05, w=0.9, between the u=2.93/5.17 upper windows; panel at u=-7.0 (overlapping the u=-6.45 upper window) moved to u=-7.39, w=0.65, clear of that window and the corner; stacked u=-5.37 panels narrowed (upper w=0.85, lower w=0.7 - the lower also clipped both lower windows) to sit in the gap between the u=-6.45/-4.29 windows. All elevations checked: panels are front-only, no panel/opening overlap remains on front, side, rear or loggia elevations.

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-6.gltf` == `candidate.gltf`, rebuild verified no-arg.
