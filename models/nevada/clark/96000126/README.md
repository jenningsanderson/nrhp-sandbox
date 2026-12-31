---
nrhp_ref: 96000126
name: Boulder Dam Park Museum
state: nevada
county: clark
city: Overton
address: NV 169, W side
gers_id: b0d01528-93e9-4f2c-a780-ae0034354d9f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.44097388125
lat: 36.531540234375
eave_height_m: 4.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000126
anchor:
  lon: -114.44097388125
  lat: 36.531540234375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000210000008e31c1ba3b9c5cc0e3f505990944424095cc5603399c5cc08dc2e4fc03444240c03a3366379c5cc0c70270fd054442405b47b0cc369c5cc0b28a92eb014442406e5cb521359c5cc07cb94f8e024442407adc5ca1349c5cc063e712b3034442409e561bad349c5cc039f29b1d04444240f1b33632349c5cc03920ae410444424086cf317b349c5cc0201a27cf0644424062c8a0c9349c5cc06ee580b806444240a3ce37fd349c5cc09cbf098508444240d3c5014f359c5cc0c00bb66c0844424097c1bdd7359c5cc041aa17320d44424025be24df369c5cc0d57d5b0b0e4442404227840e3a9c5cc060fd440a0a444240007d11233a9c5cc04eee77280a4442408ff2ddf7399c5cc01893fe5e0a444240187ac4e8399c5cc08f954eda0a444240128cde043a9c5cc0361c3b4d0b4442408f37f92d3a9c5cc059f21da10b444240dc7580713a9c5cc047e350bf0b4442405f3d93a23a9c5cc06b2ffda60b444240dce8adcb3a9c5cc0d03c258c0b444240e232b8f73a9c5cc0594e42e90b444240c5c0841b3a9c5cc0354415fe0c444240dc2dc9013b9c5cc01c5833d70e4442400593d1b73b9c5cc0640a31f20d444240419479f53b9c5cc02e0bdc700e444240ed61d45a3d9c5cc0b86ae8b00c44424088403f9d3c9c5cc0cbadff290b4442403a1625323d9c5cc0b98ac56f0a44424034fdc8633c9c5cc0615fa1c5084442408e31c1ba3b9c5cc0e3f5059909444240
  bbox:
  - -114.4412448
  - 36.5313086
  - -114.4406858
  - 36.5317029
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000126 — Boulder Dam Park Museum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Boulder Dam Park Museum / Lost City Museum (1935 CCC, Overton). NPS Text Section 7 + Photos 1-2 viewed: handmade sundried adobe brick Pueblo Revival, 25-inch walls on sandstone cobble foundation 14-18 in, cut sandstone sills/tamarisk lintels, single/double casements with iron grills, flat stepped roof enclosed by sandstone-capped parapet 18 in, wood/ceramic canales, exposed vigas on posts forming porches SE + SW, original 1,990 sq ft plus 1973/1981 wings (buff block/stucco) enclosing ruin - modelled as stepped flat-roof adobe complex in footprint; reconstructed pueblo/pit house exhibits not modelled as museum building.

## Match decision

ACCEPT top: score 90.0, point-in-footprint, named Lost City Museum, 1088.7 m2, margin 90.0.
Anchor = footprint ring vertex-mean (-114.44097388125, 36.531540234375),
never the NRHP point [-114.44077390899997, 36.53147987500006]. Footprint 1088.7 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Lost City Museum'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 5.6 m. Parapet/eave 4.2 m, stepped upper parapet/chimney 5.6 m from photos; Overture height 4.17 m consistent.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): stepped flat-parapet volumes given upper parapet walls with a sandstone cap, foundation plinth trimmed to the complex, viga porches on both SE (retained) and SW/west faces with viga ends, canales at parapet corners, grilled casements with sandstone sills on the 1935 core front, and later wings distinguished by a contrasting band and foundation bands. Reconstructed pueblo/pit-house exhibits remain not modelled as the museum building. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 96000126 Boulder Dam Park Museum

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/2.5/2.5/3.5/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Stepped adobe complex roofs warp into large sloped planes; vigas porches SE/SW, canales, grilled casements and original vs wing distinction weak.
footprintProblem: none

## Assessment
Pueblo Revival adobe palette, flat stepped parapet intent and named Lost City Museum 1089 m2 footprint correct.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Rebuild as stepped flat parapet volumes, add viga porches/canales/grilled windows, distinguish 1935 core from later wings.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: stepped flat-parapet volumes given upper parapet walls with a sandstone cap, foundation plinth trimmed to the complex, viga porches on both SE (retained) and SW/west faces with viga ends, canales at parapet corners, grilled casements with sandstone sills on the 1935 core front, and later wings distinguished by a contrasting band and foundation bands. Reconstructed pueblo/pit-house exhibits remain not modelled as the museum building.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Stepped flat-parapet volumes still warp into large sloped roof planes in render; viga porches/canales/grilled casements and original-vs-wing distinction weak.
footprintProblem: none

Assessment: Parapet caps, plinth, SE/SW porches, canales and wing band present; massing/footprint unchanged, openings regular.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
