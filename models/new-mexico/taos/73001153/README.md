---
nrhp_ref: '73001153'
name: Martinez, Severino, House
state: new-mexico
county: taos
city: Taos
address: 2 mi. from Taos Plaza, on the Lower Ranchitos Rd.
gers_id: 6cbf5d52-78de-448e-a7ab-f6ddc7b1626e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.60819767
lat: 36.40117468
eave_height_m: 3.6
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001153.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001153.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001153
sculpt: sculpt.py
anchor:
  lon: -105.60819767
  lat: 36.40117468
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008694fa0dee665ac015a8c5e0613342408a17b089f1665ac0e84f768e5c33424076edc15aeb665ac05f63f261513342404e0757e5e7665ac027dc2bf3563342408694fa0dee665ac015a8c5e061334240
  bbox:
  - -105.6084923
  - 36.4009211
  - -105.6079038
  - 36.4014245
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001153 — Martinez, Severino, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Severino Martinez hacienda (early 19th c.): adobe hacienda 90x101ft around placita, high parapet fire walls notched with troneras, wooden portal across facade and later portales on all four placita walls, 11ft zaguan entrance wide enough for ox cart. Photos viewed: exterior adobe wall with small openings, rear/north side.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `6cbf5d52-78de-448e-a7ab-f6ddc7b1626e` v2, score None, dist None m,
area 1327.4 m², name Hacienda de los Martinez Museum, evidence ['reassigned from overture-nm-buildings.json'].
REASSIGNED: listed candidates (score32.2/27.9, c.199m2 bars W/E of NRHP point) are neighbouring buildings; named Overture footprint 'Hacienda de los Martinez Museum' 6cbf5d52 v2 (OSM) lies c.148m NE of NRHP point, rectangular outline c.27x31m matching documented 90x101ft hacienda. NRHP point appears offset SW. Explicit rejection of listed candidates.
Anchor = footprint ring vertex-mean (-105.60819767, 36.40117468), never the NRHP point
(-105.60945990499994, 36.400301538000065).
Footprint problem: rectangular outer-wall outline incl. placita; modelled as perimeter wings around courtyard.

## Model / stages / palette / heights

1. Massing: footprint-rooted 51.49×27.02 m plan on footprint axes
   (u at 131.4°, front at +v), courtyard roof, eave 3.6 m / total 4.1 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.6 m / total 4.1 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Portales on all four placita walls with columns, courtyard doors, 11ft arched zaguan, tronera slits, regular exterior door/window rhythm on footprint edges, notched parapet blocks, canales. Remaining: exterior portal across facade not separable from wall plane.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Hacienda rebuilt at the documented c.90x101ft scale inside the oversize footprint, the remainder demoted to a low yard wall and ground plane; perimeter wings around a light placita with portales on all four walls, courtyard doors proud on wing faces, 11ft arched zaguan and enlarged exterior window rhythm plus tronera slits on the actual north/south walls, notched parapet and canales; stucco with explicit baseColorFactor. Placement of the documented-size hacienda within the oversize footprint is inferred, not documented fact. Remaining: footprint far larger than the documented hacienda.
