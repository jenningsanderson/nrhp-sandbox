---
nrhp_ref: '82003668'
name: Wilson, J. L., Building
state: oklahoma
county: bryan
city: Durant
address: 202 W. Evergreen St.
gers_id: b6be3cc9-6f3d-44a7-8a03-9d7c5f92806f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held reassigned among near-tie candidates
lon: -96.38032054
lat: 33.99097657
eave_height_m: 7.6
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003668.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003668.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003668
sculpt: sculpt.py
anchor:
  lon: -96.38032054
  lat: 33.99097657
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d30be313571858c0d90d36d0d7fe4040cf577f3a541858c00f27309dd6fe4040cf882d98531858c019952fc3dafe404080272d5c561858c07e40fbecdbfe40405d37a5bc561858c0b4bb5175d9fe404044a7e7dd581858c001c92a5bdafe4040431a1538591858c0df6e490ed8fe404079477cdd581858c0b5c189e8d7fe4040ccb8043b591858c022f47d82d5fe40400331bf89571858c0f88e75ccd4fe4040d30be313571858c0d90d36d0d7fe4040
  bbox:
  - -96.3804462
  - 33.9908691
  - -96.3801022
  - 33.9910866
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held reassigned among near-tie candidates
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003668 — Wilson, J. L., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1901 J.L. Wilson Building two-story rusticated ashlar masonry approx 54 ft wide x 90 ft long faces south painted grey, first-floor display glass + recessed entry, wood awning full front with clerestory above, second floor/corner/cornice pressed tin, tin pilasters between single-sash windows wooden casements, ornate cornice; photos show corner stone/tin commercial block, sign band, paired colonnettes.

## Match decision

Chosen GERS `b6be3cc9-6f3d-44a7-8a03-9d7c5f92806f` v4, score 25.4, dist 14.6 m,
area 412.1 m², sources Microsoft ML Buildings.
REJECTED top candidate 7e023bd6 (492 m2 40.9 m long merged, dist 13.7) and east strip; chose b6be3cc9 dist 14.6 m area 412 m2 vs nomination approx 452 m2; score 25.4; identity_held reassigned.
Anchor = footprint ring vertex-mean (-96.38032054, 33.99097657), never the NRHP point
(-96.38016056699996, 33.99079344200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.5×24.9 m block (centre offset -3.28,-0.44 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.6 m / total 8.7 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): display glass, wood awning/clerestory, pressed-tin pilasters/cornice, sign band. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 82003668 Wilson, J. L., Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: identity_held reassigned (score 25.4, 14.6m, top candidate rejected as merged); display glass, wood awning/clerestory, pressed-tin pilasters/cornice and sign band barely read in square slab
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story ashlar commercial mass area close to nomination, grey paint suggested, but corner colonnettes and ornate cornice lost.
Regression/detail check: Windows regular sparse, no spurious dormers/chimney; cornice/sign silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2.5/2.5/3/2 = 2.40
Verdict: HELD
Largest discrepancy: identity_held reassigned (score 25.4, 14.6m, top candidate rejected as merged); display glass, wood awning/clerestory, pressed-tin pilasters/cornice and sign band barely read in square slab
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (display glass, wood awning/clerestory, pressed-tin pilasters/cornice, sign band). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
