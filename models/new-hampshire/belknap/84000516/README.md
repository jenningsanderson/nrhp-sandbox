---
nrhp_ref: 84000516
name: Dana Meeting House
state: new-hampshire
county: belknap
city: New Hampton
address: Dana Hill Rd.
gers_id: 712a06cf-3700-41e2-be23-32c5f707c6f2
overture_version: 2
status: finished
held_reason: null
lon: -71.632264425
lat: 43.642663225
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000516
sculpt: sculpt.py
anchor:
  lon: -71.632264425
  lat: 43.642663225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000875bf40478e851c01efb592c45d245401672005878e851c091ae3ec340d24540e1da3f0576e851c0321ccf6740d245401d249fb275e851c02aa913d044d24540875bf40478e851c01efb592c45d24540
  bbox:
  - -71.6323452
  - 43.6425905
  - -71.6321837
  - 43.642736
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 91abef9a-2b42-41ac-b9f7-b2bf939eaa31
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000516 — Dana Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1-story wooden meetinghouse, eastern long side to Dana Hill Rd, clapboard cornerboards fieldstone foundation, 12/12 sash moulded trim, box cornice lateral eaves, close gable verges returns, asphalt gable roof, brick chimney north slope near ridge; each facade 5 bays, east central double doors pilasters/lintel sheltered 1-story open gable entry porch basket arches sign, 2 windows each side; north/south gable ends central door flanked 2 windows each side + attic louver; west rear 5 high windows central higher. Photo 1 east/north viewed.

## Match decision

CONFIDENT exact-name candidate 712a06cf score50 name-sim1.00 area171.6m2 (dist46.2m NRHP point offset); others unnamed far, rejected.
Anchor = footprint ring vertex-mean (-71.632264425, 43.642663225), never the NRHP point
(-71.63288499999999, 43.64283075000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 84°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/steps as documented;
   lettering/sign text not modelled.

Heights eave 4.2 m / total 7.4 m. Eave 4.2/total 7.4m from 1-story form + Photo 1 proportion.
Gaps/inference flagged in match decision; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84000516 Dana Meeting House
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Make chimney brick and add basket-arch porch/sign detail.
footprintProblem: none
One-story gable meetinghouse with east entry porch matches exact-name footprint and photo.
Five-bay east/west and gable-end door/window/attic-louver rhythm follows Section 7 closely.
Porch columns/roof and cornice band present; chimney is white accent.
Identity confident by exact name despite NRHP point offset; footprint 4.
