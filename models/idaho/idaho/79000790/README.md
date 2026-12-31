---
nrhp_ref: '79000790'
name: St. Gertrude's Convent and Chapel
state: idaho
county: idaho
city: Cottonwood
address: W of Cottonwood
gers_id: 7e7bc40f-64b3-40d1-989c-061e944f8e89
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.3912645625
lat: 46.033458575
eave_height_m: 11.0
total_height_m: 29.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000790.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000790.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000790
sculpt: sculpt.py
anchor:
  lon: -116.3912645625
  lat: 46.033458575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000210000006c94f59b09195dc028e89bd9530447409c2f9ba509195dc0c96999565404474080457efd10195dc0ed73c641530447407ab6589b10195dc0fc33283f4e044740643843160e195dc04384c99e4e04474029ad646c0d195dc06bda20ee45044740abfb11d00e195dc05f741eba450447408d5830960e195dc061aea0c442044740ca1af5100d195dc07e5182fe42044740faa12d420c195dc04216b36f380447404e8fb7a60a195dc01ff818ac380447409b5a11900a195dc0a20a7f8637044740491a379009195dc0ccb73eac37044740249ddc4a0a195dc00eb67d34410447402b46a7f809195dc0c7ef1241410447409c46a4b709195dc0027855b14204474084c256bf08195dc096653ed642044740ba90fde208195dc06c3c7da944044740736e6ea708195dc02414b6fa4504474001857afa08195dc0e8853b1746044740723dc04909195dc0818010244a0447408b99339108195dc01c73e83e4a04474031adf2a908195dc01b118c834b044740cc6e1c6709195dc0eb5edd674b0447401f84807c09195dc05c14877d4c044740965b5a0d09195dc0fd0b4e8e4c044740e382d83e09195dc06688be164f04474055b4835b08195dc0a8774c384f0447401926097808195dc0a13e13ab5004474002d369dd06195dc07d2079e750044740bad8b45208195dc047212466510447406d24647b08195dc023597677530447406c94f59b09195dc028e89bd953044740
  bbox:
  - -116.391662
  - 46.0329445
  - -116.391044
  - 46.0338238
footprint_problem: too-big
publishable: false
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000790 — St. Gertrude's Convent and Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf` (judge fix,
= candidate). No stage-4 (judge gate). Status held: below pass bar,
awaiting independent re-judge.

## Evidence (Section 7 read; Photos viewed)

Section 7 + exterior photo from southeast viewed: three-story Romanesque Revival blue porphyry stone convent and chapel on raised foundation, 50x127 ft basilican chapel with pair of 97 ft corner towers on east front, louvered belfry openings, domed Bavarian roofs, all openings round-arched, outset center bay with statue niche (statue not modelled), seven-bay chapel with buttresses, round-arched window + oval window per bay, gabled roof with parapet gables; 127x164 ft convent wing, nine bays, center entry with one-story portico, second-story balcony on Romanesque columns, round-arched openings, remodelled mansard/third story, brick south addition.

## Match decision

Chosen GERS 7e7bc40f-64b3-40d1-989c-061e944f8e89 v4, score 90.0, dist 0.0 m, area 2095.2 m2, Overture 2026-12-16.0. Point-in-footprint score 90 but 2095 m2 merged outline (97 m long) is too-big/wrong-shape for the two documented blocks; chapel (south narrow wing) and convent (north block) modelled inside outline extents at documented proportions. Tower total capped at documented 97 ft = 29.6 m in SPEC total via towers; eave/total fields are main roof.
Anchor = footprint ring vertex-mean (-116.3912645625, 46.033458575), never the NRHP point
(-116.39132191599998, 46.03344963400008).
Footprint problem: too-big.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 90°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 11.0 m / total 29.6 m from nomination form,
documented dimensions and photo proportion.
Wall [0.50, 0.46, 0.42, 1], roof [0.46, 0.48, 0.49, 1], accent [0.13, 0.19, 0.26, 1], texture stone.
Gaps: Merged outline includes grounds/additions; statue omitted (niche only), crosses as plain finials; interior altar not modelled.

## Judge reviews

Independent judge (did not sculpt): scores massing/openings/features/
materials/footprint 3/4/3/3/2 = 3.00, verdict HELD (pass bar mean >= 3.5, none < 3,
footprint >= 3). Largest discrepancy: Merged too-big footprint and unverified orientation; convent hip roof vs remodelled mansard, chapel parapet gables missing, oval windows rectangular, tower domes cone-like, portico/balcony support unclear, statue niche a blank panel.
footprintProblem: too-big

## Stage 5 fix (2026-12-31)

Mansard-profile convent roof (steep frustum + cap), chapel parapet-gable triangles both ends, true oval bay windows, stacked domed tower caps, portico cheek walls + inner columns grounding balcony, arched recessed niche (no statue). Footprint/orientation unchanged - held.
Regression check: documented opening counts/bay rhythm retained, plain
sash/arch openings (no X/star), no lettering/statue, all added geometry
grounded/seated, wall baseColorFactor documented colour (not beige).
Awaiting independent re-judge; no new scores claimed.

## Stage 6 fix (2026-12-31, after HELD stage-5 judge 3/2/3/3/2 = 2.60)

Palette separated: lighter blue-porphyry stone walls, pale grey roof/domes, lighter blue-grey glazing so round arches read; tower caps rebuilt as stepped domed tiers (no pointed cone); pale string courses and light remodelled third story above convent stone walls. Too-big merged footprint unchanged.
footprintProblem: too-big. Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.
