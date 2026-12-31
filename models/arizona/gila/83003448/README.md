---
nrhp_ref: '83003448'
name: Holy Angels Church
state: arizona
county: gila
city: Globe
address: 231 S. Broad St.
gers_id: 837e4cbe-8d81-4db9-8bb4-8fd82b94a41a
overture_version: 2
status: held
held_reason: 'identity reassigned: named church matches dims, point-in ancillary rejected'
lon: -110.78634112
lat: 33.3949837
eave_height_m: 8.6
total_height_m: 15.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003448
sculpt: sculpt.py
anchor:
  lon: -110.78634112
  lat: 33.3949837
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000098f331c456b25bc004a337818eb2404057f036ca55b25bc08aef1f668ab2404012f758fa50b25bc03b1856968db240407113ffc151b25bc05db4b6df90b240404175bd7e52b25bc0bc32b96290b2404059fca6b052b25bc0154a703491b2404098f331c456b25bc004a337818eb24040
  bbox:
  - -110.7865458
  - 33.3948486
  - -110.7861925
  - 33.3950563
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'identity reassigned: named church matches dims, point-in ancillary
    rejected'
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003448 — Holy Angels Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

Tufa-stone church 96x46 ft, two-story symmetrical massing, square four-story bell tower at southwest corner, gabled sheet-metal (terne) roof, stepped parapet facade/baptistry with curvilinear apex, trio of recessed arch entry doors, quatrefoil stained-glass window in arched stone panel, tall arched side stained-glass windows, basement expressed on sloping site. Photos viewed.

## Match decision

Chosen GERS `837e4cbe-8d81-4db9-8bb4-8fd82b94a41a` v2, score 47.2, dist 10.4 m,
area 424.3 m², name Holy Angels Roman Catholic Church, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Rejected point-in 173.3m2 ancillary; named church 10.4m, area 424.3m2 matches documented 96x46ft=410m2.
Anchor = footprint ring vertex-mean (-110.78634112, 33.3949837), never the NRHP point [-110.78626672599995, 33.39481983400003].
Identity flag: identity_held: name+size reassignment.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.9×29.4 m block on footprint axes (u at 111.5°, front at +v), gable_v roof.
2. Openings/features: 2 floor(s), 3 front bays, 6 side bays, arch openings per Section 7/photos.
3. Refinement: towerL, stepped_parapet, cross, steps, chimney as documented; lettering not modelled.

Heights eave 8.6 m / total 12.5 m from nomination form and photo proportion.
Palette wall [0.62, 0.58, 0.52, 1], roof [0.7, 0.68, 0.65, 1], texture stone. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Four-storey southwest bell tower made dominant with level openings and pyramid cap; stepped facade parapet with curvilinear-apex centre tier and quatrefoil disc window; trio of arched entries; tall arched side windows single-level (stacked storeys and invented chimney removed); basement band/windows. Regression: cross retained, stone/terne palette unchanged.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 83003448 Holy Angels Church

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/4/4 = 3.00
Verdict: HELD
Largest discrepancy: Four-storey southwest bell tower, stepped/curvilinear facade parapet and quatrefoil window are barely legible; tall arched side windows are split into two stacked storeys and trio of arch entries is a single door.
footprintProblem: none

## Critique
- Massing/roof 3/5, openings/bays 2/5, features 2/5, materials/color 4/5, footprint fit 4/5.
- Four-storey southwest bell tower, stepped/curvilinear facade parapet and quatrefoil window are barely legible; tall arched side windows are split into two stacked storeys and trio of arch entries is a single door.

## Regression / detail check
Stone/terne palette plausible, cross present; invented chimney. Window stacking is a regression against single tall openings. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Four-storey southwest tower is still smaller than in the photo and quatrefoil/trio entries are small, but stepped curvilinear parapet, single-level tall arched side windows and basement band now read.
footprintProblem: none
Regression: stacked side windows and invented chimney removed; cross and stone/terne palette retained.
