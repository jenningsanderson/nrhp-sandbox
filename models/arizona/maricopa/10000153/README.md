---
nrhp_ref: '10000153'
name: Converse, Ralph, House
state: arizona
county: maricopa
city: Phoenix
address: 6617 N. Central Ave.
gers_id: 41e5722b-8262-47d8-9877-64eb5681cde7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07305921
lat: 33.53348845
eave_height_m: 3.8
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000153.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000153.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000153
sculpt: sculpt.py
anchor:
  lon: -112.07305921
  lat: 33.53348845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000001241e614ae045cc00f35c0bb4bc4404080f277efa8045cc068dce56c4bc44040dffab0dea8045cc03119d8744ec44040035bca9ea9045cc0559396804ec440405c5e1498a9045cc0d7b331c04fc44040138fd5f7ab045cc06ca11ae54fc440404f4b62ffab045cc0b4c9e1934ec440402a5206b3ae045cc0c634d3bd4ec44040244d17bdae045cc0a36428dd4cc4404076172829b0045cc0c1d9f7f24cc44040cf488446b0045cc0763aebae47c44040b83764a8af045cc07c3fdaa447c440409af0a6b6af045cc0360f160445c440406ac82e07b0045cc0b38c1e0945c44040d0036910b0045cc0e91be26943c440407d810f14ae045cc0fb2aaf4b43c4404071491f04ae045cc0b2fcaf2946c44040544db5bbac045cc0be068e1546c4404019a831c6ac045cc08af9032f44c440402c393822a9045cc02b95a6f743c44040df3fcc14a9045cc00c5c1e6b46c4404072214553ac045cc0ee42739d46c440404fa78647ac045cc0ab3308bd48c440401e79d624ae045cc070a58dd948c440401241e614ae045cc00f35c0bb4bc44040
  bbox:
  - -112.073259
  - 33.5333037
  - -112.072807
  - 33.5336882
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000153 — Converse, Ralph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

1935 Pueblo Revival single-story adobe estate 7262sqft, elongated irregular U plan, multi-level flat roof behind horizontal parapet, blunted corners, battered stucco-adobe walls, 115ft front courtyard wall with wooden gate, entrance roof steps down on wood posts/vigas, carved doors, wood casements, canales, five-car carport extending southern section around rear courtyard/pool, verandas with low clay-tile roofs on stucco columns, guesthouse contributor (separate candidate, not modelled). Text read; photos in text.

## Match decision

Chosen GERS `41e5722b-8262-47d8-9877-64eb5681cde7` v2, score 26.0, dist 14.0 m,
area 991.9 m², sources OpenStreetMap, Microsoft ML Buildings, margin vs best other candidate 2.3.
nearest score26.0 dist14.0m area991.9m2 merged house+courtyard walls/carport; modelled U ranges within, shrunk toward documented 675m2. identity_held assumptive/merged. Next 401.3m2 likely guesthouse/partial.
Anchor = footprint ring vertex-mean (-112.07305921, 33.53348845), never the NRHP point
(-112.07336619699998, 33.53323091200008).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): five-car carport rebuilt as open post structure (flat roof slab on stucco columns, no walls); 115 ft x 6 ft courtyard wall completed with wooden gate, gate posts, ventana slats, end gates and return wall; battered base band added. Merged courtyard/carport identity cap unchanged (guesthouse still absent).

Palette wall [0.84, 0.76, 0.64] / roof [0.6, 0.38, 0.28] / dark glass [0.08, 0.11, 0.15],
texture stucco. Heights eave 3.8 m / total 4.3 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 10000153 Converse, Ralph, House (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF placeholder, photos in text. Identity held: merged courtyard/carport footprint.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.0/3.0/2.5/3.5/2.0 = 2.80
Verdict: HELD
Largest discrepancy: Merged house+courtyard-wall+carport footprint is oversized against the documented 7,262 sq ft house, and the five-car carport is modelled as a solid walled block instead of an open carport
footprintProblem: merged

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Elongated irregular U massing, multi-level flat parapet roofs, entrance canopy on posts, veranda roof slab on columns, canale token boxes and vigas are present in broad Pueblo Revival form, with correct stucco palette/TEXTURE (renderer-ignored) and clay-tile veranda roof colour. But the 115 ft courtyard wall is only a short west segment with no wooden gate, blunted/battered walls are not expressed, and the guesthouse contributor is absent.

## Regression + detail check

Regression/detail: veranda/canopy/canales are evidenced but simplified; openings regular/on-plane. Solid carport block is a defining-feature error. Merged identity caps footprint fit at 2. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 3.0/3.0/3.5/3.5/2.0 = 3.00
Verdict: HELD
Largest discrepancy: Merged house+courtyard-wall+carport footprint is oversized against the documented 7,262 sq ft house and the guesthouse contributor is absent
footprintProblem: merged

Critique + regression: Stage-5 fix verified: five-car carport rebuilt as an open post structure with flat roof slab (no walls) and the 115 ft courtyard wall completed with wooden gate/posts/ventana slats/return wall, plus battered base band. Elongated irregular U massing, multi-level flat parapet roofs, entrance canopy, clay-tile veranda roof on columns, canales/vigas remain in broad Pueblo Revival form; stucco palette/texture (renderer-ignored) correct. Regression: none vs stage 3, but wall/gate legibility is weak in render and merged identity caps footprint at 2.
