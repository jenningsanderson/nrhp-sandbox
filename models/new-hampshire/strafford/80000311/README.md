---
nrhp_ref: 80000311
name: Milton Town House
state: new-hampshire
county: strafford
city: Milton
address: NH 16 and Town House Rd.
gers_id: f5eb95f8-5c19-4813-a3c4-4d67e1869e35
overture_version: 4
status: finished
lon: -70.9847507
lat: 43.4403874
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000311
sculpt: sculpt.py
anchor:
  lon: -70.9847507
  lat: 43.4403874
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f092ee9d07bf51c040eb2b595fb84540ccd0782208bf51c030a017ee5cb84540a4e7717305bf51c013bbb6b75bb84540c2d20a1d05bf51c08f3287495db84540c22e2f6505bf51c03b623e6a5db84540d426f33405bf51c0e27261495eb8454051d20d5e05bf51c0ace9d55b5eb845402d2a3d2e05bf51c0e7b9cf3b5fb8454086cb2a6c06bf51c052b241cb5fb84540fde71f3306bf51c0c96cdad660b84540a98a04ae06bf51c0bc900e0f61b845407f958d1807bf51c06409c61c5fb84540f092ee9d07bf51c040eb2b595fb84540
  bbox:
  - -70.9848715
  - 43.440299
  - -70.9846871
  - 43.440462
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
  sculptor_agent: 0b6cf77a-5eef-429e-bbf1-8d9450ebb49a
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000311 — Milton Town House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1803 meetinghouse cut down to one story 1855; clapboard gable roof 52x42 ft, 16 windows 12/12 shuttered (6 north, 4 west, 3 east, 3 south interspersed with 2 entrances), small toilet addition east (3 windows, 1 door), iron hitching railing north/west, chimney center north wall rising near ridge. Photos PDF viewed (pound caption page; building form from Section 7).

## Match decision

REJECTED all tranche candidates (nearest 205 m, score 0). Reassigned in same Overture release to f5eb95f8 ML footprint at published location 43.440468,-70.984958 in triangular junction of Town House Rd/NH125, plan ~13.8x11.7 m vs nomination 15.8x12.8 m. identity_held: reassignment beyond tranche candidates.
Anchor = footprint ring vertex-mean (-70.9847507, 43.4403874), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -17.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps/dormers as documented; lettering not modelled.

Heights eave 3.6 m / total 6.4 m from nomination form, stated dimensions and photo proportion.

## Judge reviews

# Judge review — 80000311 Milton Town House
Judge agent: separate judge
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Toilet addition is blank and closed shutters are missing; add its 3 windows/door and shutters, verify reassigned footprint.
footprintProblem: unsure-match
One-storey clapboard gable form and window counts 6 north/4 west/3 east/3 south plus two south entrances match Section 7.
Iron hitching rails north/west and north-wall chimney are documented details.
Openings are regular; no invented dormers or tower.
Model plan is smaller than 52x42 ft and identity rests on published-location reassignment, hence footprint 3.
