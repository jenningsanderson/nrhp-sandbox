---
nrhp_ref: 83004206
name: Acworth Silsby Library
state: new-hampshire
county: sullivan
city: Acworth
address: Intersection of Cold Pond and Lynn Hill Rds.
gers_id: 3fb8d484-2d9f-4230-8218-99602cfcbee0
overture_version: 1
status: finished
lon: -72.29249238888889
lat: 43.21818338888889
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004206.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004206.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004206
sculpt: sculpt.py
anchor:
  lon: -72.29249238888889
  lat: 43.21818338888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000005ae55311b81252c08b4e965aef9b4540f48cd882b91252c050920953ef9b45400ccfa67eb91252c00371c394ed9b4540fa91c778b91252c0404d2d5beb9b4540190dcf01b81252c07c09ba62eb9b4540d74b5304b81252c01c15ee4bec9b4540f6c65a8db61252c0ec905154ec9b4540d263a593b61252c0212812a7ee9b454066063b0fb81252c050acae9eee9b45405ae55311b81252c08b4e965aef9b4540
  bbox:
  - -72.2925727
  - 43.21812
  - -72.2923921
  - 43.218242
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 1e897fb9-cf34-4ff7-bda3-e7da043dc180
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004206 — Acworth Silsby Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1.5-story brick in red mortar, hipped Vermont sea-green slate roof, T plan; front block 40x18ft 3 bays, centre projecting pavilion, semicircular arch recessed double doors + fanlight, 5 granite steps between buttresses, corbelled cornice, brick gable with granite tablet + finial, paired 1/1 windows with coloured-glass transoms flanking and on sides; rear wing 25x24ft, four narrow windows each side, pair at rear; fieldstone foundation, granite water table; chimney through wing ridge. Photo 1 viewed.

## Match decision

Chosen GERS `3fb8d484-2d9f-4230-8218-99602cfcbee0` v1, score 25.2, dist 39.8 m,
area 152.5 m², sources OpenStreetMap. confident by name convergence: exact name 'Acworth Silsby Library' class library, 39.8m, 152.5m2 T-plan outline matching 40x18ft front + 25x24ft wing; score 25.2 only because NRHP point offset. Rejected nearer 24.2m/326m2 unnamed rectangle (wrong size/plan) and Acworth Town Hall 199.9m.
Anchor = footprint ring vertex-mean (-72.29249238888889, 43.21818338888889), never the NRHP point
(-72.29193928399997, 43.218362186000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.4×14.5 m frame (u at 90.0°),
   blocks/roofs per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tablets/plaques as
   documented; lettering not modelled.

Heights eave 4.6 m / total 7.4 m. Eave 4.6m/total 7.4m from 1.5-story form, 40x18ft front block + Photo 1.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 83004206 Acworth Silsby Library
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Add the brick gable finial and buttresses flanking the granite steps.
footprintProblem: none

T-plan brick library, sea-green slate hip roofs, projecting center pavilion with semicircular arch double doors and fanlight match photo.
Paired windows flanking entry, four narrow rear-wing windows per side, corbelled cornice bands, name tablet and date block present.
Coloured-glass transoms and red mortar not legible; steps/buttresses simplified.
Exact-name T-plan footprint convergence is confident despite point offset.
