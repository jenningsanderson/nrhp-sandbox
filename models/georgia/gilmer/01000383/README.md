---
nrhp_ref: 01000383
name: Cartecay Methodist Church and Cemetery
state: georgia
county: gilmer
city: Ellijay
address: Jct. of Roy Rd and GA 52
gers_id: c85a8664-87ea-48c0-94fb-1feb8a04d610
overture_version: 2
status: held
held_reason: assumptive nearest, modern church rejected
lon: -84.3896276
lat: 34.64430695
eave_height_m: 3.7
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000383
sculpt: sculpt.py
anchor:
  lon: -84.3896276
  lat: 34.64430695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a91cee7ef01855c0444651b17b524140fb8adaa2f11855c04b6b1d667952414092b245d2ee1855c0a08f8d9b755241403f4459aeed1855c0996ac1e677524140a91cee7ef01855c0444651b17b524140
  bbox:
  - -84.3897483
  - 34.6442141
  - -84.3895069
  - 34.6443998
publishable: false
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: assumptive nearest, modern church rejected
  sculptor_agent: fe2303c2-e522-4ce7-9a6d-01b1a276a40a
  judge_agent: f566b2a0-7fb2-4759-91ef-fd833796fd4a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000383 — Cartecay Methodist Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text+Photos PDFs viewed (Photo 1 exterior))

1859 wood-frame front-gabled meetinghouse, novelty/drop-board siding, tin roof, fieldstone pier foundation, boxed eaves with gable returns and wide frieze, front (NW) facade two symmetrically placed four-panel doors, rectangular gable vent, no front windows, four evenly spaced 6/6 windows each side, rear gable vent; 1948 lower narrower rear gable addition + late-1950s/early-60s single-room rear addition offset south. Photo 1 viewed (front+north side, cemetery).

## Match decision

Chosen GERS `c85a8664-87ea-48c0-94fb-1feb8a04d610` v2, score 33.6, dist 6.4 m,
area 203.3 m², sources OpenStreetMap, Microsoft ML Buildings.
score 33.6, nearest 6.4m, area 203.3m2, margin 15.7 over named modern Cartecay United Methodist Church (1214.7m2 at 62.2m, explicitly rejected as the later church). 10.4x20.4m rectangle = church + rear additions at Roy Rd/GA 52 junction; assumptive nearest<=25m, identity_held.
Anchor = footprint ring vertex-mean (-84.38962760, 34.64430695), never the NRHP point
(-84.38979086099994, 34.644377527000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 50°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Front-gabled white novelty-board church 10.4m wide, twin front doors, no front windows, four 6/6 side windows per side, tin roof, stone piers; two lower rear gable additions stepped down. Colour from photo (white) / tin grey.

Heights eave 3.7 m / total 7.0 m from nomination stories/form
and photo proportion; Overture height 3.6406121253967285 checked. Palette wall
[0.88, 0.86, 0.8, 1], roof [0.55, 0.57, 0.58, 1], accent [0.25, 0.24, 0.22, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Strengthened boxed eave/wide frieze with front gable returns and enlarged fieldstone piers. Assumptive identity (unsure-match) cannot be resolved by geometry and remains flagged.
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/gilmer/01000383

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and photo 1 exterior viewed from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: identity is assumptive (score 33.6, nearest 6.4 m) and boxed-eave/gable-return/frieze and stone-pier detail are weak at render scale
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + photo 1. Front-gabled white novelty-board meetinghouse, twin symmetrically placed front doors, no front windows, four evenly spaced 6/6 side windows, tin roof, and two lower narrower stepped rear gable additions all match text/photo. Modern named Cartecay United Methodist Church (1214.7 m2, 62.2 m) explicitly rejected; chosen 203.3 m2 / 10.4x20.4 m rectangle fits church+additions by size/form, hence footprint fit 3 but unsure-match flag retained. Regression/detail: window/door regularity correct; gable vent present in kind, no spurious spire/chimney/signage.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: identity remains assumptive (score 33.6, nearest 6.4 m; modern named church rejected) — geometry cannot confirm it
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Front-gabled white novelty-board meetinghouse, twin front doors/no front windows, four evenly spaced 6/6 side windows, tin roof and two stepped lower rear gable additions match Section 7/photos 1/3/5/6; stage-5 boxed eave/frieze/gable returns and fieldstone piers now read. Regression/detail: door/window regularity correct, gable vent present, no spurious spire/chimney/signage.
