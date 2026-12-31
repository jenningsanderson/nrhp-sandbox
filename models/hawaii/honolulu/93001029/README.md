---
nrhp_ref: "93001029"
name: "Burningham, Thomas Alexander, House"
state: hawaii
county: Honolulu
city: Honolulu
address: "2849 Pali Highway"
gers_id: 947c7cd9-e8ab-4f68-986c-863395a7a86c
status: held
held_reason: "roof dominates facade; paired casement/Wyatt detail not legible in render"
footprint_problem: none
lon: -157.84018621666667
lat: 21.335170225
eave_height_m: 3.35
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001029
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.5, materials_color: 3.0, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: "roof dominates facade; paired casement/Wyatt detail not legible in render"
  review_status: "independent re-judge after stage-5 fix (rejudge-6.json); see JUDGE.md"
  evidence_label: "nomination Text Section 7 + Photo 1 (NPS cache) viewed vs fresh render; rebuild exit 0, candidate hash = rounds/stage-5.gltf"
sculpt: sculpt.py
anchor:
  lon: -157.84018621666667
  lat: 21.335170225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000000d0000004809b07ee2ba63c09e6b4e14d75535408fe3874ae3ba63c0c4b5357dd1553540716eb834e3ba63c0008c67d0d0553540eb39e97de3ba63c0070d58cdce55354032005471e3ba63c073672618ce5535403b41518fe3ba63c0f0d0c144cd5535405915e126e3ba63c0da6c510bca553540f1cbaa19e3ba63c0f83d4569ca5535404d6ac3bce2ba63c0d52b1b8cc75535405db34b0ae2ba63c097b90a73cc553540aa5093cfe1ba63c0aaa0fda3ca553540f28cc756e1ba63c0de793df3cd5535404809b07ee2ba63c09e6b4e14d7553540
  bbox: [-157.8402783, 21.3350761, -157.8400072, 21.3353131]
publishable: false
---

# 93001029 - Burningham, Thomas Alexander, House

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 1, lon/lat
outline). Rounds stage-1/2/3 saved in rounds/ plus stage-5 fix, rendered
render.png and compared with photo evidence. No generic generator, no
photo textures. County index/README are the coordinator's; not touched.

## Evidence

Nomination Text Section 7 read in full (cache) + Photo 1 viewed (facade, inset left-corner lanai, steps, paired casements at right). Text: single-story 3-bedroom bungalow (1910), flared hipped composition-shingle roof, raised battered lava-rock foundation, stucco walls textured with lava rock; inset left-corner lanai dominates facade with battered lava-rock piers, concrete floor, board-and-batten ceiling with three large beams, 11 concrete steps, double bi-fold doors to living room, single door to front bedroom right of lanai, leaded-glass Wyatt window with transoms above; bedroom windows paired casement with five-light transoms.

## Match

Point-in-footprint, score 90, 375.1 m2 OSM outline per judge; model rectangularized/stepped within it, lanai inset carved inside, foundation/roof overhang beyond outline.

## Stages

1. Massing: stepped orthogonal body, flared hip roof, rear wing.
2. Openings/features: inset corner lanai, piers, steps, bi-fold/Wyatt/casements.
3. Materials/refinement: lanai beam, foundation/eave bands; candidate judged HELD (mean 3.00).
5. Fix round (judge HELD mean 3.00, largest discrepancy roof overwhelming facade/lanai; verdict stays HELD pending independent re-judge): roof rebuilt at photo proportions -- low wide flare with deep eaves over main body only, upper hip inset, rear wing roofed separately, walls end at skirt eave (no poke-through); inset lanai opened up with battered (stepped-taper) lava piers, 11 steps, double bi-fold doors, Wyatt window + transoms with leaded divisions, three lanai ceiling beams; paired casements with 5-light transoms modelled as pairs; unevidenced lanai rails removed; legacy stage parameters removed.

## Palette / heights

Wall [0.82, 0.76, 0.66, 1], roof [0.38, 0.34, 0.3, 1], accent [0.3, 0.24, 0.2, 1], texture stucco.
Eave 3.35 m, total 5.4 m (see sculpt.py; estimated from
text/photo proportions against footprint except where text dimensions noted).

## Judge summary (prior, intact)

Independent judge, stage-3 candidate: mean 3.00, verdict HELD.
Full scores, largest discrepancy and fix instructions in JUDGE.md.
No final verdict/score for the stage-5 fix -- independent re-judge follows.

## Gaps

Footprint problem: none. Plan rectangularized from OSM outline; rear wing stepped from footprint without textual evidence; roof colour assumed (B/W photo); lava-textured stucco does not read at this scale.
