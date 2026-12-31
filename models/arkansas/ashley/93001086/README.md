---
nrhp_ref: '93001086'
name: Crossett Experimental Forest Building No. 8
state: arkansas
county: ashley
city: Crossett
address: AR 133 S of Crossett
gers_id: 8f7bcc29-406c-497d-af03-63303b0273b1
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity held: assumptive/merged match, see README match decision'
lon: -91.93863213
lat: 33.03334169
eave_height_m: 3.1
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001086
sculpt: sculpt.py
anchor:
  lon: -91.93863213
  lat: 33.03334169
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000142d2faf12fc56c0667f45234484404050792a9611fc56c0e3fc4d28448440404458439811fc56c083c0caa14584404055bdfc4e13fc56c0b344679945844040977e784c13fc56c0480a760d44844040142d2faf12fc56c09c08d11044844040142d2faf12fc56c0667f452344844040
  bbox:
  - -91.9386785
  - 33.0333268
  - -91.9385734
  - 33.033375
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity held: assumptive/merged match, see README
    match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001086 — Crossett Experimental Forest Building No. 8

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo plates in Text PDF viewed; separate Photos PDF is a not-digitized placeholder)

c.1940 CCC plain frame 1.5-story rectangular small residence, novelty siding, composition gable roof, interior chimney at gable intersection. Documented east elevation one-bay central front porch gabled roof intersecting main, four 6/6 double-hung, louvered vent pediment; north two 6/6 first + one second, rear L door stoop; west varied 6/6 incl double centre, rear L gable; south two 6/6 + smaller second. Photo viewed: long front facade, central projecting gable porch, windows either side, dark siding, light roof. Footprint long axis is EW, so long facade is modelled south and orientation discrepancy flagged. Photos PDF placeholder; plate in Text viewed.

## Match decision

Chosen GERS `8f7bcc29-406c-497d-af03-63303b0273b1` v4, score 32.4, dist 7.6 m,
area 49.4 m², sources Microsoft ML Buildings. score 32.4, dist 7.6m, area 49.4m2, margin 16.2 over 371m2 OSM complex north (rejected: main complex, too large for small residence); nearest <=25m, 9.8x5.3m fits small residence; assumptive identity_held=true, orientation flagged.
Anchor = footprint ring vertex-mean (-91.93863213, 33.03334169), never the NRHP point [-91.93860975799998, 33.033443601000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination (see sculpt.py `massing`).
2. Openings/features: bay rhythm, doors/windows, porch/tower/chimneys per Section 7/photos (`openings`).
3. Refinement: rails, dormers, bands, steps, documented silhouette details (`refine`).

Heights eave 3.1 m / total 5.4 m from story count and photo proportion.
Palette WALL [0.45, 0.38, 0.3, 1] ROOF [0.55, 0.54, 0.5, 1] ACCENT [0.18, 0.22, 0.24, 1] texture wood, from documented materials (B/W photos; colour inferred where nomination silent, flagged).
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photo plates were sufficient for form; no signage lettering modelled.

## Judge reviews

# Judge — 93001086 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: documented east long-facade front is modelled on the south because footprint long axis is EW — orientation discrepancy flagged by sculptor
footprintProblem: none

Small 1.5-storey gabled residence, central projecting gable porch, four front 6/6 windows, pediment louver, rear L and interior chimney match photo/form; footprint size fits small residence and larger complex was rejected. Novelty siding/light roof inferred. Regression/detail: regular front rhythm, chimney at intersection present, no dormer/signage; orientation must be resolved against footprint/road before pass.
