---
nrhp_ref: '70000415'
name: San Jose de Gracia Church
state: new-mexico
county: taos
city: Las Trampas
address: N side of the Plaza
gers_id: 4f95a41f-32a1-4348-8420-59b4faab77af
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.7581423
lat: 36.13130816
eave_height_m: 9.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000415
sculpt: sculpt.py
anchor:
  lon: -105.7581423
  lat: 36.13130816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000050e3defc86705ac0b2bad573d2104240c7ce256687705ac048aef60bd1104240eb4e1ce585705ac0cbc05ce6cf104240f04dd36787705ac0c815cdb9ca1042400ffa884e85705ac010e26f20c91042406fa69df584705ac01b8af150ca1042400f84bfba85705ac0c23ef0e7ca1042409ee51eb784705ac073c34a60ce1042409323f83a84705ac0c0328001ce1042409987a7b283705ac06c8a11d3cf1042405dc87e7184705ac001023164d0104240f22b312a84705ac030c84c58d1104240b0c33d3b85705ac0f41f2d29d2104240aa036a7b85705ac036cd3b4ed110424050e3defc86705ac0b2bad573d2104240
  bbox:
  - -105.7582645
  - 36.1311379
  - -105.7580382
  - 36.1314225
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000415 — San Jose de Gracia Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

San Jose de Gracia, Las Trampas (1760-76): single-nave cruciform adobe church 100x52ft outside, walls 4-6ft thick rising c.34ft, transepts + projecting apse, south facade no towers, projecting buttresses enclosing recess with outdoor choir balcony, paneled main door, two windows in east nave wall, flat roof raised over transept with transverse clerestory, forecourt graveyard with low adobe wall/gate. Photos viewed: south/front and north/rear elevations with twin small crosses on facade buttresses.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `4f95a41f-32a1-4348-8420-59b4faab77af` v2, score None, dist None m,
area 306.6 m², name None, evidence ['reassigned from overture-nm-buildings.json'].
REASSIGNED: candidate list omitted the church (nearest listed 127m+). Overture footprint 4f95a41f v2 (OSM+ML, subtype religious/class church) sits c.10m east of NRHP point on north side of plaza; cruciform outline c.20x31m matches documented 52x100ft plan. Explicit rejection of listed candidates as neighbouring houses.
Anchor = footprint ring vertex-mean (-105.7581423, 36.13130816), never the NRHP point
(-105.75837152849677, 36.13137188550875).
Footprint problem: none - cruciform outline matches plan; forecourt wall not in footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.43×31.15 m plan on footprint axes
   (u at 178.1°, front at +v), flat roof, eave 9.5 m / total 11.0 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 9.5 m / total 11.0 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Removed invented bbox side/back windows; only two documented east nave windows on cruciform edge; nave/transept/clerestory stepped volumes; facade buttresses, recessed choir balcony+rail, paneled door, crosses; stucco lightened. Remaining: facade orientation within diagonal footprint approximate; forecourt wall not in footprint.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Roof slabs replaced by inset roofs with parapet strips; facade buttresses tapered in three steps with larger crosses; balcony recess deepened with posts, deck and rail, paneled main door and choir door proud on the recess back wall; clerestory windows proud on its face; still only the two documented east nave windows, enlarged on the cruciform edge; light stucco with explicit baseColorFactor. Remaining: facade recess/roof forms simplified; forecourt wall not in footprint.
