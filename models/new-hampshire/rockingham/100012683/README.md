---
nrhp_ref: 100012683
name: Boardman, Langley, House
state: new-hampshire
county: rockingham
city: Portsmouth
address: 152 Middle Street
gers_id: 82a9a249-b075-49fb-8979-2ec1d3d728b6
overture_version: 3
status: finished
held_reason: null
lon: -70.761293672
lat: 43.073885189
eave_height_m: 10.4
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012683.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012683.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012683
sculpt: sculpt.py
anchor:
  lon: -70.761293672
  lat: 43.073885189
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000006c088ecbb8b051c00042dab573894540491e3e9fb7b051c0194229b572894540ba7dfbdfb6b051c012932694748945402cddb820b6b051c00be423737689454037dec25fb8b051c093ef085d78894540e9297288b8b051c03a6288f7778945407e175badb8b051c0e08c502278894540969e44dfb8b051c04bcd792178894540f5eb9804b9b051c09365d2f0778945402f74db74bab051c03b12d49574894540060c3785bab051c0713f3b3b748945400c11267bbab051c0e82d1ede738945403562c158bab051c0ad156d8e73894540cadc7c23bab051c00cf09359738945402aa09adcb9b051c06cf8cc487389454048a23c98b9b051c0efa8d667738945403c3c3a64b9b051c05a4524af738945401e543df4b8b051c012f5824f738945406c088ecbb8b051c00042dab573894540
  bbox:
  - -70.7613843
  - 43.0738131
  - -70.7611162
  - 43.0739857
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012683 — Boardman, Langley, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Not-digitized at NPS (2026 listing); Mapillary search Commonwealth360 + web Buildings of New England/NH Preservation: c.1804-06 high-style Federal, 3-story 5x3-bay rectangular, hipped roof, 4 tall brick chimneys, flushboard facade, double paneled door fanlight+sidelights under elliptical flat-roof porch denticulated cornice columns scrolled capitals, Palladian window above entrance in elliptical surround, Ionic portico.

Mapillary: see evidence above; imagery CC BY-SA 4.0 with creator named where used, otherwise not used / none found.

## Match decision

Confident: 82a9a249 score105.9 point-in-footprint area241 name 'Langley Boardman House', floors3, roof hipped in Overture; margin clear.
Chosen GERS `82a9a249-b075-49fb-8979-2ec1d3d728b6` v3, identity: confident.
Anchor = footprint ring vertex-mean (-70.761293672, 43.073885189), never the NRHP point [-70.76117899999997, 43.073866000000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis -30° from east, roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, dormers/pinnacles as documented; lettering not modelled.

Heights eave 10.4 m / total 13.2 m from nomination/web form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 100012683 Boardman, Langley, House
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Undocumented 2-story side wing and solid-cylinder porch flatten the elliptical Ionic portico; open the porch and verify wing against footprint/photo.
footprintProblem: none
3-story 5x3-bay block, hipped roof and four tall brick chimneys match Federal form; Palladian arch above centre door present.
Front/side window rhythm regular on all floors, no regression to irregular openings.
Porch columns/fanlight-sidelight detail only token; blue-grey roof and pale flushboard plausible.
Confident exact-name point-in-footprint match (241 m2); model plan close, wing needs evidence check.
