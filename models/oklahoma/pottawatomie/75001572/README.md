---
nrhp_ref: '75001572'
name: St. Gregory's Abbey and College
state: oklahoma
county: pottawatomie
city: Shawnee
address: 1900 W. MacArthur Dr.
gers_id: 432bdd1f-dd77-4a5d-a5d7-ded0577097bc
overture_version: 2
status: finished
held_reason: null
lon: -96.95423441
lat: 35.3676215
eave_height_m: 19.0
total_height_m: 30.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001572.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001572.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001572
sculpt: sculpt.py
anchor:
  lon: -96.95423441
  lat: 35.3676215
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000024000000c4639a44183d58c0b86ae8b00caf4140b842b346183d58c0959a3dd00aaf41408f50d8ea173d58c000db66cf0aaf4140e4011bc6133d58c0dd60a8c30aaf414079c1f1c6133d58c0cb0f5ce509af414003dce2d0113d58c04e9253e009af41404589f1f5103d58c09053cfdd09af4140e569aff4103d58c0a1d22de00aaf414089e9e7f20b3d58c0bf19ebd10aaf41402acaa5f10b3d58c047e350bf0baf4140e27904920b3d58c0b3237abe0baf4140ee27be350b3d58c089a4ccbc0baf4140fa48a5330b3d58c0f93fd1860daf414071aab5300b3d58c0b6ba9c1210af4140a747aef60b3d58c075f9201510af414047286cf50b3d58c0f114cd5e11af4140162532bd0e3d58c0c290306711af414040a4dfbe0e3d58c01cc8c4f70faf4140e686f0790f3d58c0454772f90faf414027423404113d58c0c2c47afe0faf41405cf9d115113d58c03f9ea74b10af4140bc8b4171113d58c03f9ea74b10af414074c5d67d113d58c069c1300510af4140a9e96976133d58c0cefc6a0e10af41409ddf8b8a133d58c0ec9f4c4810af4140c0cc77f0133d58c0815f234910af4140a285bafe133d58c075f9201510af41401f1acc15143d58c075f9201510af41400dc0ab8a153d58c05db7521910af4140aea06989153d58c0b0253f3d11af4140b20fb22c183d58c0ebe1cb4411af4140dc8e5f2e183d58c039e16fc50faf4140766792fd183d58c0f81ff4c70faf414035a61600193d58c09a0986730daf4140ca65ed00193d58c0e2e995b20caf4140c4639a44183d58c0b86ae8b00caf4140
  bbox:
  - -96.9546511
  - 35.3674886
  - -96.953808
  - 35.3677186
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001572 — St. Gregory's Abbey and College

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1915 Tudor Gothic Benedictine Hall, five-story 90x260 ft, deep-red brick with white terra-cotta embellishments, turreted central tower ~100 ft with empty south niche for St Gregory statue (statue not modelled as spire), crenellated parapets/turrets, regular grouped windows, central projecting tower bay with arched entry. Photo: south facade, twin turrets flanking tower, wings 4-5 stories.

## Match decision

Chosen GERS `432bdd1f-dd77-4a5d-a5d7-ded0577097bc` v2, score 90.0, dist 0.0 m,
area 1486.5 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in named 'Benedictine Hall' area1486.5, 76.6x25.3m vs nomination 79.2x27.4m.
Anchor = footprint ring vertex-mean (-96.95423441, 35.36762150), never the NRHP point
(-96.95418712399999, 35.36764431900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 76.6×25.3 m block on footprint axes
   (u at 0°, centre offset 0.45,-2.0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 19.0 m / total 30.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: deepened brick, widened/raised central tower, larger twin turrets with terra-cotta rings, crenellated parapets, niche. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 75001572 St. Gregory's Abbey and College
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/4/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: central turreted tower ~100ft renders thin/short, twin turrets/crenellated parapets and white terra-cotta detail weak, deep-red brick pale; empty statue niche correctly not a spire
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Five-story Benedictine Hall long wings, grouped regular windows, central projecting tower bay/arched entry present; named point-in footprint size excellent.
Regression/detail check: Windows regular grouped, turrets/crenellation present, statue niche empty, no spurious dormers.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/4/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: stage-5 fix improves but does not fully resolve: central turreted tower ~100ft renders thin/short, twin turrets/crenellated parapets and white terra-cotta detail weak, deep-red brick pale; empty statue niche correctly not a spire
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (deepened brick, widened/raised central tower, larger twin turrets with terra-cotta rings, crenellated parapets, niche). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
