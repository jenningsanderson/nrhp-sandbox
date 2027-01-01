---
nrhp_ref: '84002998'
name: Crawford House
state: oklahoma
county: custer
city: Clinton
address: 600 N. 13th St.
gers_id: 3078894b-c14b-4c1c-bfd8-98f6f5fbdf9d
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: assumptive nearest-footprint
  match (score 32, 8m), no road/address evidence in match data'
lon: -98.97627732
lat: 35.51936463
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002998.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002998.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002998
sculpt: sculpt.py
anchor:
  lon: -98.97627732
  lat: 35.51936463
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006dab59677cbe58c097fcf4447cc24140f0445a747cbe58c0227cde4378c241400f362b917abe58c01644ee3378c24140df9a85877abe58c0d94ddf217bc2414020fd40037bbe58c0c10b11267bc24140039f7aff7abe58c0738236397cc241406dab59677cbe58c097fcf4447cc24140
  bbox:
  - -98.9763461
  - 35.5192933
  - -98.9762286
  - 35.5194174
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: assumptive
    nearest-footprint match (score 32, 8m), no road/address evidence in match data'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002998 — Crawford House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1906 one-and-one-half-story modified Victorian/plains cottage, frame, clapboard siding, paired double-hung sash on east and south, panel-and-glass front door facing southeast, veranda with wooden balustrade on six posts with decorative brackets wrapping south/east, asphalt-shingled hipped roof with gabled dormers east and south, flat centre with brick chimney; 1982 metal carport on north (not modelled). Photos 1-3 viewed.

## Match decision

Chosen GERS `3078894b-c14b-4c1c-bfd8-98f6f5fbdf9d` v4, score 32.0, dist 8.0 m,
area 131.4 m², sources Microsoft ML Buildings, margin 10.0.
ASSUMPTIVE: nearest candidate 8.0m, score 32.0, margin 10.0 over 167m2 neighbour at 18m; 10.6x13.6m outline with NE notch fits house+SE veranda plan and cottage scale; no address/road convergence in data, identity_held flagged for judge/coordinator.
Anchor = footprint ring vertex-mean (-98.97627732, 35.51936463), never the NRHP point
(-98.97637580599996, 35.51948426100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°,
   u -6.2..4.4 m, v -7.9..5.8 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, awnings/porch/turret/signage as documented;
   lettering not modelled.

Heights eave 3.4 m / total 6.4 m from nomination description and
photo proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient (for 100002874, photos embedded in Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 84002998 Crawford House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok3-3 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: assumptive identity_held nearest 8m score 32 with no address/road convergence; veranda brackets/balustrade and paired sash simplified
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): One-and-half-storey cottage with hipped roof, gabled dormers, wraparound veranda on posts, chimney and clapboard walls matches photos in form. Identity risk dominates.
Regression/detail check: Dormers regular east/south, chimney present, porch posts present, no spurious spire.
