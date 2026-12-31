---
nrhp_ref: '10000018'
name: Crossett Methodist Church
state: arkansas
county: ashley
city: Crossett
address: 500 Main St.
gers_id: bae02bc6-d7ef-45d3-88f3-f612a3e4f00e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.96207129
lat: 33.13041772
eave_height_m: 6.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000018
sculpt: sculpt.py
anchor:
  lon: -91.96207129
  lat: 33.13041772
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000000a46cabb8ffd56c042dc8b1eae90404087acc9ae8ffd56c055c9b6c2aa904040ed94b31c8dfd56c0857b65deaa904040b80b282f8dfd56c05f4b23c1af90404059db148f8bfd56c0ff42ead1af9040401215aa9b8bfd56c03f26080db3904040a087da368cfd56c098295206b3904040358ccc6d8cfd56c0f68ab84ac1904040316eb42d94fd56c0d3b4d5f6c09040408555061f94fd56c0c39d0b23bd9040402d4abf3390fd56c0d508fd4cbd904040aa99b51490fd56c0cd920035b5904040968cadb195fd56c0f1b09af8b4904040366d6bb095fd56c04425bf8fb4904040816500039cfd56c02d87cc4bb4904040b0d293e89bfd56c036be405aad904040351ce09398fd56c0a12c7c7dad9040400b86298098fd56c02104e44ba8904040307f85cc95fd56c07a354069a8904040efd412e195fd56c0548f34b8ad904040cc1b711294fd56c0b3c57fcbad904040d220600894fd56c09714692cab9040408c63c9c191fd56c073c8bc44ab90404050be45cc91fd56c02467bc08ae9040400a46cabb8ffd56c042dc8b1eae904040
  bbox:
  - -91.9626472
  - 33.130136
  - -91.961643
  - 33.1308988
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000018 — Crossett Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged/complex footprint, western lobe unmodelled. No judge scores claimed; awaiting independent judge.

## Evidence

1949 Tudor/Gothic Revival red-brick church (John Parks Almand) + 1959 fellowship hall/daycare: five separate masses in linear N-S layout connected by loggias/hallway - fellowship hall (N, cross-gabled), chapel wing (front-gabled, L plan), central sanctuary (1.5-story front-gabled, steep multi-color clay-tile roof, flared eaves, east parapet tapering to thin metal steeple with bell cut-out, recessed pointed-arch cast-stone entry with angel statues and stained-glass trefoil, five pointed-arch stained-glass side windows with flat buttresses), Yarborough/classroom wing (half-hipped), daycare wing (S, hipped); loggias pierced by four pointed-arch openings with cast-stone tracery; green tile/doors/muntins. Section 7 read; photo pages viewed.

## Match decision

Chosen GERS `bae02bc6-d7ef-45d3-88f3-f612a3e4f00e` v2, score 90.0, dist 0.0 m,
area 3863.9 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, area 3863.9 m2, 25-point outline 94x84 m: merged/complex footprint extending far west of the five described masses (likely neighbouring/administration mass merged in OSM). Identity of church complex certain; footprint_problem merged/complex. Model builds the five documented masses + loggias in the eastern portion fronting Main St; western merged lobe not modelled.
Anchor = footprint ring vertex-mean (-91.96207129, 33.13041772), never the NRHP point
(-91.96187314399998, 33.13064575100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses per nomination plan (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows and identity features per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimney/signage detail as documented.

Heights eave 6.2 m / total 13.0 m from nomination form and
photo proportion. Palette wall [0.5, 0.28, 0.22, 1], roof [0.3, 0.45, 0.38, 1], accent [0.8, 0.76, 0.68, 1],
texture brick. Gaps/inference: Wing window rhythms simplified; angel statues/tracery not modelled; steeple simplified; west merged lobe omitted deliberately.

## Judge reviews

# Judge — 10000018 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: central sanctuary identity — steep tile roof, parapet tapering to thin metal steeple with bell cut-out, pointed-arch cast-stone entry with angel statues/trefoil and loggia arches — is missing or barely legible
footprintProblem: merged

Five linear masses with green roofs and red-brick palette follow the complex layout, but wing window rhythms, five pointed-arch sanctuary windows/buttresses, loggia tracery and steeple are simplified/absent. Footprint is merged/complex (3863.9 m2, extending west) and western lobe is deliberately unmodelled, so footprint fit fails the bar despite certain identity. Regression/detail: regular mass rhythm but sparse openings; steeple silhouette absent, no signage; statues correctly not replaced by a spire but omitted.
