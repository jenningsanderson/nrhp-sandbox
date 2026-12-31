---
nrhp_ref: '86001094'
name: Home Stake Oil and Gas Company Building
state: oklahoma
county: seminole
city: Seminole
address: 315 E. Broadway
gers_id: 5b1911b4-876d-4b4c-ac5e-998803a29b55
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.66759747
lat: 35.22381878
eave_height_m: 7.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001094
sculpt: sculpt.py
anchor:
  lon: -96.66759747
  lat: 35.22381878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004e34fe33b92a58c003756feaa89c41403b055493bb2a58c038fefad7a89c4140708edf80bb2a58c0e21291aba29c4140786e90ffb82a58c0d608b3bfa29c41409be84e0bb92a58c0d410b0b1a69c4140a737482db92a58c04051d9b0a69c41404e34fe33b92a58c003756feaa89c4140
  bbox:
  - -96.667699
  - 35.223714
  - -96.667541
  - 35.223905
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.0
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

# 86001094 — Home Stake Oil and Gas Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-story brick commercial/office building; photo: raised parapet, three upper front windows with stone lintels, arched entry, ground storefront, long side elevation with regular windows. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `5b1911b4-876d-4b4c-ac5e-998803a29b55` v4, score 90.0, dist 0.0 m,
area 284.1 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
awaiting judge. Anchor = footprint ring vertex-mean (-96.66759747, 35.22381878), never the NRHP point [-96.66766337099995, 35.22390056900008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.9×14.3 m block on footprint PCA axes (u at 85.9°,
   bbox scaled to footprint area), flat roof, 2 storey(s).
2. Openings: 3 front bays, 6 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 7.4 m / total 8.4 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): raised parapet + awning were at v=W2 (detached band); moved to front end (u=W2) attached; arched entry + three upper windows with stone lintels made readable; brick darkened. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 86001094 Home Stake Oil and Gas Company Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/4 = 2.8
Verdict: HELD
Largest discrepancy: raised parapet renders as detached band, arched entry/stone lintels/storefront on far front barely read, brick pale
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story commercial/office block point-in footprint with three upper front windows and long side regular windows coded.
Regression/detail check: Windows regular, parapet present detached, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/2.5/3/4 = 3.20
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: raised parapet renders as detached band, arched entry/stone lintels/storefront on far front barely read, brick pale
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (raised parapet + awning were at v=W2 (detached band); moved to front end (u=W2) attached; arched entry + three upper windows with stone lintels made readable; brick darkened). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
