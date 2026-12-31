---
nrhp_ref: '02000032'
name: Sacred Heart Church
state: arizona
county: cochise
city: Tombstone
address: 592 East Safford St.
gers_id: 36ba3637-5887-47cd-9708-f48f9a69f9f5
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.06409686
lat: 31.71414014
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000032
sculpt: sculpt.py
anchor:
  lon: -110.06409686
  lat: 31.71414014
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000354af2b718845bc08df22785d4b63f407b359b221b845bc00fc5d3e1d7b63f40e6fc5e541c845bc0203bb9f0cdb63f409f11b6e919845bc09e680d94cab63f40354af2b718845bc08df22785d4b63f40
  bbox:
  - -110.0642291
  - 31.7140286
  - -110.0640087
  - 31.7142316
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000032 — Sacred Heart Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Sacred Heart complex, 3 contributing buildings; modelled building is the 1947 church (named footprint): stucco over concrete block, concrete foundation, gable roof corrugated metal, south front gable with cross, tall narrow side windows, entry porch. 1881 rectory/parish office and 1882 hall are separate footprints, not modelled here. Photos 6-7 (1947 bldg) viewed.

## Match decision

Chosen GERS `36ba3637-5887-47cd-9708-f48f9a69f9f5` v1, score 51.0, dist 9.2 m,
area 273.4 m², name 'Sacred Heart Catholic Church', sources ['OpenStreetMap']. Named 'Sacred Heart Catholic Church' score 51.0, dist 9.2m, area 273.4m2, margin 25.4 over parish-office footprint; complex flag: only 1947 church modelled.
Anchor = footprint ring vertex-mean (-110.06409686, 31.71414014), never the NRHP point
(-110.06396954799999, 31.714043122000078).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 15.1×18.2 m on footprint axes
   (u at 157.6°, offset (1.5,1.8) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): contributing complex added on its own footprints: 1881 rectory/parish office (named Overture footprint, dormers, porch + upper veranda) and 1882 Old Church/parish hall (unnamed candidate footprint east, identity_held for that footprint, gothic windows); 1947 church unchanged in form. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 4.6 m / total 7.4 m from nomination form and photo proportion.
Wall [0.93, 0.9, 0.84, 1], roof [0.55, 0.56, 0.58, 1], accent [0.3, 0.26, 0.22, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 02000032 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: only the 1947 church is modelled; the 1881 rectory/parish office and 1882 hall contributing buildings are absent
footprintProblem: complex

## Critique
Gable-roofed stucco church, entry porch, front cross and tall narrow gothic side windows match photos 6-7 in broad form. Openings are regular in code (four per side) though render occlusion makes them look sparse/uneven. Corrugated-metal grey roof and pale stucco palette fit. Named footprint is convincing for the 1947 building, but as a 3-building complex the model is incomplete.

## Regression/detail check
No complexity without evidence; cross is correctly a cross, windows regular, no dormers/chimneys invented. Detail gap is complex completeness, not silhouette invention.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: 1882 hall sits far from the church/rectory on an identity-held unnamed footprint, so the three-building complex reads scattered rather than as the documented parish group
footprintProblem: complex

### Critique
1947 church gable form, entry porch, cross, tall narrow windows and stucco/corrugated palette still match; rectory (dormers, porch/veranda) and hall (gothic windows) are now present, fixing the stage-3 absence. Rectory dormer/roof detail is messy at render scale and openings on the added buildings are sparse.

### Regression/detail check
Added buildings are documented contributing resources, so not unevidenced complexity; window regularity retained on church, weaker on rectory/hall; cross silhouette correct, no signage issue.
