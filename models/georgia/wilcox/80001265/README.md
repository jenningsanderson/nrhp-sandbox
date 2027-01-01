---
nrhp_ref: '80001265'
name: Wilcox County Courthouse
state: georgia
county: wilcox
city: Abbeville
address: U.S. 280 and U.S. 129
gers_id: 797d9889-2485-4666-bf76-6fdddbe70db3
overture_version: 2
status: finished
held_reason: null
lon: -83.30648793
lat: 31.99257156
eave_height_m: 7.6
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001265
sculpt: sculpt.py
anchor:
  lon: -83.30648793
  lat: 31.99257156
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000001051966b9bd354c043f68b2320fe3f40e6d1e8699bd354c0a60bb1fa23fe3f4002695abd9ed354c04703780b24fe3f402ce807bf9ed354c019d3026a20fe3f406dd795e09ed354c019d3026a20fe3f40383701e19ed354c0e4350aa41ffe3f40c6c03a8e9fd354c0373465a71ffe3f4079ded7929fd354c08fb234a616fe3f408b355ce49ed354c03cb4d9a216fe3f405595c7e49ed354c00717e1dc15fe3f40bb74dda59ed354c0dd9733db15fe3f40e4f38aa79ed354c0b5c8d17712fe3f40089ff7109ed354c08b49247612fe3f409d5ece119ed354c0da626d4210fe3f40692332079cd354c0b6e8ae3610fe3f40d4635b069cd354c0bbcdc06d12fe3f40e0ccf9739bd354c068cf656a12fe3f40b64d4c729bd354c00717e1dc15fe3f405700f84c9bd354c00717e1dc15fe3f40a5e25a489bd354c01977de2120fe3f401051966b9bd354c043f68b2320fe3f40
  bbox:
  - -83.3066146
  - 31.9924349
  - -83.3063527
  - 31.9927375
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: fe2303c2-e522-4ce7-9a6d-01b1a276a40a
  judge_agent: f566b2a0-7fb2-4759-91ef-fd833796fd4a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001265 — Wilcox County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text PDF only; Photos PDF not digitized (placeholder))

1903 Neo-Classical courthouse (Frank P. Milburn), cream brick with granite trim, faces small square at US280/US129 crossroads, two of three entrances face highways and are Ionic tetrastyle (differently detailed), third plain side entrance, main facade sweeping flight of steps to heavy-based brick columns and pedimented entry, pressed-metal portico ceilings, octagonal Baroque dome with lantern, hooded clocks four directions, courtroom round-arch windows alternating with pilasters. Photos PDF not digitized - text only.

## Match decision

Chosen GERS `797d9889-2485-4666-bf76-6fdddbe70db3` v2, score 115.0, dist 0.0 m,
area 694.2 m², sources OpenStreetMap, Microsoft ML Buildings.
score 115.0 point-in-footprint + exact name, margin 101.6; 694.2m2, 24.8x33.4m with north and south portico projections in outline.
Anchor = footprint ring vertex-mean (-83.30648793, 31.99257156), never the NRHP point
(-83.30648909699994, 31.992663897000057).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Cream-brick block with two Ionic tetrastyle porticoes (north heavy-based brick columns, south plain columns), plain west side entry, hipped roof, octagonal Baroque dome with clocks/lantern. Main facade taken as south, flagged text-only inference.

Heights eave 7.6 m / total 15.8 m from nomination stories/form
and photo proportion; Overture height 10.348846435546875 checked. Palette wall
[0.8, 0.7, 0.54, 1], roof [0.36, 0.38, 0.4, 1], accent [0.62, 0.58, 0.5, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Moved tetrastyle columns to portico edges, thickened them with capitals/heavy bases, and added pressed-metal portico ceiling slabs. South main-facade orientation remains text-only inference.
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/wilcox/80001265

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and text-only evidence (Photos PDF not digitized) from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: tetrastyle portico columns are inset/small against the hip roof and main facade taken as south is a text-only inference; pressed-metal portico ceilings not readable
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: text-only, labelled as such. Score 115 point-in-footprint+name, 694.2 m2 / 24.8x33.4 m with north+south portico projections in outline, and model uses both projections: north heavy-based brick columns, south plain columns, plain side entry, sweeping main steps. Cream brick/granite trim, round-arch courtroom windows alternating with pilasters, octagonal Baroque dome with hooded clocks and lantern all present. Regression/detail: arch rhythm regular; dome/clock silhouette reads, portico pediments weak.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 3/4/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: main facade taken as south is a text-only inference and the hip roof remains oversize against the porticoes
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Text-only (Photos PDF not digitized). Stage-5 tetrastyle columns at portico edges, thickened with capitals/heavy bases, plus pressed-metal ceiling slabs make both Ionic porticoes legible; cream brick/granite trim, round-arch courtroom windows alternating with pilasters, octagonal Baroque dome with hooded clocks/lantern present. Footprint outline includes both portico projections. Regression/detail: arch rhythm regular, dome/clock silhouette reads.
