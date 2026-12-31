---
nrhp_ref: '84000462'
name: Methodist Episcopal Church, South
state: oklahoma
county: mcintosh
city: Checotah
address: 419 W. Gentry St.
gers_id: a5cb3caa-fbd6-4553-af32-a7673a3d095f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.52488355
lat: 35.47093044
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000462.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000462.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000462
sculpt: sculpt.py
anchor:
  lon: -95.52488355
  lat: 35.47093044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f0000007d6f1d2d98e157c01a6437d840bc4140e23ac61597e157c041834d9d47bc4140b47ae29494e157c0b88bd58b46bc414049f2012695e157c0ba0d0f0643bc414014e5773f93e157c08b75053642bc4140f111312592e157c010cb660e49bc41403dee5bad93e157c057772cb649bc41400204bd8193e157c08c7049c44abc4140493ab99594e157c086f5903a4bbc4140dee2868494e157c0f1bff0a54bbc4140d74d29af95e157c0e53f49264cbc414042a55bc095e157c050f63bb94bbc4140ca3a771698e157c0a33616b94cbc4140dc604d0a98e157c0b5cf19074dbc4140ff4a9d3699e157c0a94f72874dbc414094217d4999e157c0448a01124dbc41402e7079ac99e157c0eab4c93c4dbc41400ac50c439ae157c0ab47759549bc41405e25c40199e157c0528ce20b49bc4140ff33942499e157c07cf7223548bc4140ffd4d3a299e157c0b1dcd26a48bc4140168acff899e157c0c467a15346bc414058d581629ae157c09411178046bc414087e354c69ae157c0ef062c1444bc41407b38375c9ae157c08a9ddfe643bc414081b053ac9ae157c0321697f441bc4140f3542c239ae157c01473b5ba41bc4140abbcd3539ae157c0f188658e40bc4140358f0dee98e157c02155b9f53fbc414070067fbf98e157c020c54a1641bc41407d6f1d2d98e157c01a6437d840bc4140
  bbox:
  - -95.5250717
  - 35.4707019
  - -95.524545
  - 35.471116
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000462 — Methodist Episcopal Church, South

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1917 two-story smooth red-brick Federalist Revival Methodist church, limestone watertable, cross gables forming pediments on low central-hipped roof topped by 12-sided lantern with rectangular lights, west pediment half-round fanlight, brick pilasters, tall paired stained-glass panels (stationary/triple/double sash), double brick stringcourse; photos show pedimented front, lantern, tall windows, raised entry steps, later classroom wing rear.

## Match decision

Chosen GERS `a5cb3caa-fbd6-4553-af32-a7673a3d095f` v2, score 37.6, dist 2.4 m,
area 1160.0 m², sources OpenStreetMap, Microsoft ML Buildings.
score 37.6 dist 2.4 m but footprint 1160 m2 43.9x44.3 m 31 pts = church merged with later classrooms/covered walk; model sanctuary block + lower rear wing within footprint; footprint complex.
Anchor = footprint ring vertex-mean (-95.52488355, 35.47093044), never the NRHP point
(-95.52467276099998, 35.470760717000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.9×44.3 m block (centre offset 6.38,-4.01 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.6 m / total 10.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): cross-gable pediments, enlarged 12-sided lantern, fanlight, tall stained glass, deeper brick. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 84000462 Methodist Episcopal Church, South
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/2/2 = 2.0
Verdict: HELD
Largest discrepancy: footprint 1160m2/43.9x44.3m merges church with later classrooms/covered walk; cross-gable pediments, 12-sided lantern, fanlight and tall stained-glass panels absent in low slab masses
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Sanctuary plus wing massing is suggested but red brick renders pale blank, pilasters/stringcourse/entry steps do not read. Identity score 37.6 but merged footprint dominates.
Regression/detail check: Openings sparse regular, lantern missing (not spire confusion), no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/2.5/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: footprint 1160m2/43.9x44.3m merges church with later classrooms/covered walk; cross-gable pediments, 12-sided lantern, fanlight and tall stained-glass panels absent in low slab masses
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (cross-gable pediments, enlarged 12-sided lantern, fanlight, tall stained glass, deeper brick). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
