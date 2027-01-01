---
nrhp_ref: 82002307
name: Clifton Community Center and Church
state: colorado
county: mesa
city: Clifton
address: F and Main St.
gers_id: a2b8044a-d2b7-4717-ba67-63fda6446d14
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.44981855
lat: 39.091527725
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002307
sculpt: sculpt.py
anchor:
  lon: -108.44981855
  lat: 39.091527725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000080040F1DCC1C5BC0CB243493B98B43402601C523CC1C5BC0D940BAD8B48B4340ACAC6D8AC71C5BC0CD08CAC8B48B434005B0B783C71C5BC054AC1A84B98B434080040F1DCC1C5BC0CB243493B98B4340
  bbox:
  - -108.4499597
  - 39.0914546
  - -108.4496774
  - 39.0916008
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002307 — Clifton Community Center and Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: Clifton church/community center two-story brick pedimented gable fronts both elevations, arched windows pilasters, raised entries exterior stairs, metal roof chimney.

## Match decision

score115 point-in+name+address margin101; 390m2.
Chosen GERS `a2b8044a-d2b7-4717-ba67-63fda6446d14` v2, score 115.0, dist 0.0 m,
area 390 m², margin 101.2, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.812631130218506, name 'Clifton Community Center and Church', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Clifton Community Center and Church'"].
Anchor = footprint ring vertex-mean (-108.44981855, 39.091527725), never the NRHP point [-108.44977851199997, 39.09147901100005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.3×16.0 m block (u at -0.5°, front +v), gable_u roof, 2 stories.
2. Openings/features: 5 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.4 m / total 10.6 m — Overture 5.81m below eave; form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 82002307 Clifton Community Center and Church (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: pedimented gable fronts token/displaced, raised entries with exterior stairs and pilasters absent; arched windows present
footprintProblem: none
