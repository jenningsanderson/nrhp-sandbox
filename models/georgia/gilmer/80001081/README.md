---
nrhp_ref: '80001081'
name: Gilmer County Courthouse
state: georgia
county: gilmer
city: Ellijay
address: Courthouse Sq.
gers_id: f5de05da-a601-4478-91c0-8a53d94997f6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.48360392
lat: 34.69507311
eave_height_m: 7.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001081
sculpt: sculpt.py
anchor:
  lon: -84.48360392
  lat: 34.69507311
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001200000058c0a9b4ea1e55c086387b0cfb58414009707a17ef1e55c053e4b5b700594140baccfadef01e55c0d259c1cafc5841403dd92846f11e55c0ae974b4ffd58414043098e26f21e55c0af134d56fb584140721afdc3f11e55c03811fddafa584140e95ecc3bf31e55c046274badf75841407775d88ef31e55c046b18119f858414001cfac5bf31e55c0dafa8e86f8584140eed34c52f41e55c0622019bcf958414059fad005f51e55c0c28aae66f858414065bf93bbf41e55c0abbea9fef75841403491e398f61e55c0ca598e46f4584140626298b8fa1e55c0ced60b4ff9584140432674f2fd1e55c0ae8ed25bf25841400056478ef41e55c00da837a3e65841407571c053ed1e55c005b4be92f558414058c0a9b4ea1e55c086387b0cfb584140
  bbox:
  - -84.4842497
  - 34.6945385
  - -84.4830753
  - 34.6953344
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fe2303c2-e522-4ce7-9a6d-01b1a276a40a
  judge_agent: f566b2a0-7fb2-4759-91ef-fd833796fd4a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001081 — Gilmer County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text PDF only; Photos PDF not digitized (placeholder))

1898 Old Hyatt Hotel, courthouse from 1934; two-story Corinthian tetrastyle Neo-Classical brick, stone foundation, fluted columns, plain entablature, pediment with central oculus, balcony over segmentally arched entrance framed by engaged Corinthian columns, segmentally arched windows both floors, cornice of five rows raised brick at angle, steps up each end of porch (close to street), stained-glass edging to top panes (not modelled). Photos PDF not digitized - text only.

## Match decision

Chosen GERS `f5de05da-a601-4478-91c0-8a53d94997f6` v2, score 130.0, dist 0.0 m,
area 3943.8 m², sources OpenStreetMap, Microsoft ML Buildings.
score 130.0 point-in-footprint + exact name, but 3943.8m2 footprint merges historic hotel block with large later annex/jail/health-dept mass to the SE. Modelled historic block only (U-38..14,V-16..5 within footprint), flagged merged/complex; annex not modelled.
Anchor = footprint ring vertex-mean (-84.48360392, 34.69507311), never the NRHP point
(-84.48326528199999, 34.69511346400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -161°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Two-story brick tetrastyle block subset of merged footprint, hipped roof behind pedimented portico, oculus, balcony, segmental-arch windows both floors, porch-end steps. Roof form/colour inferred (text only), flagged.

Heights eave 7.4 m / total 9.9 m from nomination stories/form
and photo proportion; Overture height 6.772609710693359 checked. Palette wall
[0.55, 0.32, 0.26, 1], roof [0.35, 0.34, 0.34, 1], accent [0.22, 0.22, 0.24, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Shrank modelled historic block from 52x21 m slab to 36x19 m within merged footprint, raised eave/total, and made Corinthian tetrastyle portico dominant: deeper projection, thicker/taller columns with capitals, engaged balcony columns, deeper entablature, larger oculus, legible balcony/porch-end steps. Merged footprint too-big flag remains for re-judge.
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/gilmer/80001081

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and text-only evidence (Photos PDF not digitized) from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: 52x21 m historic-block subset of the 3943.8 m2 merged footprint reads as a long low slab; Corinthian tetrastyle pedimented portico, oculus and balcony are small/weak against the oversize hip roof
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: text-only, labelled as such. Segmentally arched windows both floors, raised-brick cornice band and brick palette present in kind, but fluted columns/entablature/pediment do not dominate the facade as described and porch-end steps are not legible. Footprint merges historic hotel block with later annex/jail/health-dept mass; modelled subset still too long/low versus a two-story tetrastyle block. Regression/detail: arch rhythm regular, but portico silhouette (pediment vs roof) is the failing detail; stained-glass edging correctly not modelled.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 36x19 m modelled subset of merged footprint still reads as a long low slab under an oversize hip roof, with a largely blank end wall; portico, though now dominant, is small against the block
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Text-only (Photos PDF not digitized). Stage-5 Corinthian tetrastyle portico with capitals/entablature/oculus/balcony/engaged columns and porch-end steps is legible and segmentally arched windows both floors are regular, per description. Footprint merges historic hotel/courthouse block with annex/jail/health-dept mass. Regression/detail: arch rhythm held; pediment-vs-roof silhouette improved but not resolved; stained-glass edging correctly omitted.
