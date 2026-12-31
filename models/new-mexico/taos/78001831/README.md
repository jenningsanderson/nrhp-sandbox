---
nrhp_ref: '78001831'
name: Bent, Gov. Charles, House
state: new-mexico
county: taos
city: Taos
address: Bent St.
gers_id: 3c24825a-1d63-4fcd-89ad-e7a62d962fe1
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.57340927
lat: 36.40867618
eave_height_m: 3.5
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001831
sculpt: sculpt.py
anchor:
  lon: -105.57340927
  lat: 36.40867618
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000006b9db81caf645ac011363cbd523442406a696e85b0645ac017f3734353344240c93d5dddb1645ac08124ecdb49344240b1e1e995b2645ac00403081f4a344240dbc2f352b1645ac082a966d65234424056629e95b4645ac09f8ec70c54344240a9bc1de1b4645ac0899ae8f3513442409160aa99b5645ac00c790437523442403849f3c7b4645ac0d9243fe2573442400e68e90ab6645ac03eeaaf5758344240cc441152b7645ac0a8ed15cc4e34424073e83e4ab6645ac019a9f7544e344240d8de5d1db6645ac036bc6aaf4f344240a9a514cfb4645ac0a2444b1e4f344240204c4002b5645ac032337dc04d344240f7b82528b4645ac0eae2db604d344240806e1e3db4645ac0d3e8c4d44c3442400983d7d3b3645ac01a811da44c3442409ee3ed52b4645ac034a14962493442401169c0c5af645ac0112dc3c947344240e2e7bf07af645ac03ecdc98b4c3442403bff76d9af645ac0912749d74c344240e2cd1abcaf645ac0ea3e00a94d344240be11ddb3ae645ac0267156444d344240f486fbc8ad645ac0dbc01da85334424089b663eaae645ac0700a2b15543442406b9db81caf645ac011363cbd52344240
  bbox:
  - -105.573689
  - 36.4084408
  - -105.573107
  - 36.408946
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001831 — Bent, Gov. Charles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Governor Charles Bent House: one-story U-shaped 150x80ft adobe, Bent St front with narrow portal over sidewalk, gallery west/office east, apartments around placita, adobe-coloured plaster, 30in walls, flat roof with sheet-metal canales, two doors + two windows to Bent St with carved diagonal wood framing, heavy adobe buttress at placita north side. Photos viewed: Bent St front looking NE, placita interior looking SE.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `3c24825a-1d63-4fcd-89ad-e7a62d962fe1` v3, score 38.4, dist 1.6 m,
area 1329.7 m², name None, evidence ['dist 1.6m'].
Top candidate score38.4 dist1.6m area1329.7m2 - proximity convergence but footprint bbox c.52x56m merged with adjoining plaza-block buildings vs documented 46x24m U; identity provisional/merged.
Anchor = footprint ring vertex-mean (-105.57340927, 36.40867618), never the NRHP point
(-105.57337731599995, 36.408531667000034).
Footprint problem: merged plaza-block footprint, U/placita not separable.

## Model / stages / palette / heights

1. Massing: footprint-rooted 55.42×46.88 m plan on footprint axes
   (u at 153.8°, front at +v), flat roof, eave 3.5 m / total 4.0 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.5 m / total 4.0 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

U-plan gallery/north/office/south wings around placita; Bent St portal segmented along and attached to front footprint edge with two doors + two windows on that wall; placita portal and heavy buttress. Remaining: wing assignment inferred in merged plaza-block outline.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Merged plaza-block shell demoted to a low outline wall; U wings separated around a light placita with parapets, Bent St two doors/two windows enlarged on the front footprint edge under a thicker-column portal, placita portal/buttress and courtyard openings proud on wing faces; stucco with explicit baseColorFactor. Wing assignment inside the merged outline is inferred placement, not documented fact. Remaining: merged footprint.
