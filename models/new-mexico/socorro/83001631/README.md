---
nrhp_ref: '83001631'
name: Sagrada Familia de Lemitar Church, Los Dulces Nombres
state: new-mexico
county: socorro
city: Lemitar
address: Off I-25
gers_id: 412d9854-d54e-4e65-9b1d-bb6cf5340b74
overture_version: 1
status: finished
held_reason: null
lon: -106.90765081
lat: 34.16073752
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001631.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001631.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001631
sculpt: sculpt.py
anchor:
  lon: -106.90765081
  lat: 34.16073752
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e80e07ae17ba5ac0b407b53a94144140056a317818ba5ac0c0e380029414414082a21e4718ba5ac04a157b1e92144140a708707a17ba5ac0d3f885579214414065bdbd1017ba5ac0d5c276418e144140fbf5f9de15ba5ac08d5830968e144140a781d54716ba5ac0795160a692144140019fc48c15ba5ac0f0f78bd9921441408466d7bd15ba5ac0fb8568be94144140b3e7d77b16ba5ac05b608f89941441404ef1b8a816ba5ac0d100834996144140b8b87cda17ba5ac0186bc9f495144140e80e07ae17ba5ac0b407b53a94144140
  bbox:
  - -106.9077435
  - 34.1605913
  - -106.9075653
  - 34.1608364
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001631 — Sagrada Familia de Lemitar Church, Los Dulces Nombres

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photos interior/entrance viewed. Early/mid-1830s modified cruciform adobe, flat earth roof covered pitched corrugated galvanized metal 1940s, sacristy north/west, adobe plaster walls 3ft, concrete footing, compound wall/camposanto south, twin bell towers concrete cupolas wooden Latin crosses c.1960, scalloped parapet facade 21ft, central cross, double-storied towers slatted vents blue false Roman arches, rectangular stained casement above double entrance, low concrete porch, tall narrow stained windows nave/transept, long axis 80ft+ transept 54ft, apse tapers north.

## Match decision

Candidate 0 named exact 236.6m2 dist84.5m, cruciform-ish outline fits 80x54ft; nearer 109m2 rectangle rejected. Flagged.
Chosen GERS `412d9854-d54e-4e65-9b1d-bb6cf5340b74` v1, area 236.6 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-106.90765081, 34.16073752), never the NRHP point (-106.90848436699997, 34.16032506400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.4×15.5 m frame (u at -80.4°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 6.4 m / total 8.6 m from nomination form and photo proportion.
Gaps/inference: Apse taper/sacristy simplified; compound wall not modelled. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Nave/transept roof planes lowered and tightened (ridges 8.6/8.2 to 7.9/7.7m), scalloped parapet enlarged with trim coping, tapered apse prism added at the east end.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Scalloped parapet facade built at the nave front with scallop cylinders, central cross and low porch; twin towers flanking the facade at full width with cupolas, crosses, slatted vent bars and blue false arches; double entrance with stained casement above; tall narrow stained windows regular on nave/transept walls. Remaining: compound wall/camposanto not modelled, apse taper simplified, scallops as half-round cylinders.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
