---
nrhp_ref: '82002315'
name: Sipple House
state: delaware
county: kent
city: Leipsic
address: Denny and Front Sts.
gers_id: 1ad8d2c2-b64d-4687-889c-867e69f18fb1
overture_version: 2
status: finished
lon: -75.51735532857143
lat: 39.2410555
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002315
anchor:
  lon: -75.51735532857143
  lat: 39.2410555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000eb88e87c1de152c0124251eadc9e4340bbbf304f1de152c0a384aae2d79e434010c4c3c51be152c0e5733804d89e4340ec7717de1be152c04919ccbada9e434099aa6a381be152c0961238c8da9e43402260634d1be152c036ea211add9e4340eb88e87c1de152c0124251eadc9e4340
  bbox:
  - -75.5174248
  - 39.2409633
  - -75.5172864
  - 39.2411225
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8cef21f3-8062-4999-8e89-2f3534248f0f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002315 — Sipple House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Sipple House (Denny and Front Sts., Leipsic). Evidence: NPS Text (continuation) + Photos 1-2 viewed (front, oblique east/rear el; rest of PDF is Alexander Laws House, NOT modelled). 1880-90 two-story cruciform single-pile frame Second Empire/Italianate: gable roof box cornice bracketed, projecting mansard-roofed central bay with dormer 2/2 sash, interior gable-end chimneys paired terra-cotta pots, balanced 3-bay centre-door facade, first-floor bow-front windows paired segmental-arch sash shallow hip caps, second-floor paired windows round-arch lintels, Empire door transom, distyle front porch + tetrastyle east gable-end porch bracket/sawnwork, one-story rear el + west lean-to. MATCH top exact-name score 51 dist 14m area 165.2. Frame u east, v north; facade north v=7.1, main v -0.74..7.1 u -5.61..5.9, rear el u -5.61..2.5 v -9.9..-0.74. Anchor unverified.

Identity confidence: confident - exact name, dist 14m, stepped outline fits main+rear el. Chosen GERS 1ad8d2c2-b64d-4687-889c-867e69f18fb1 v2,
score 51.0, dist 14.0 m, area 165.2 m2,
Overture height 4.5178751945495605, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Sipple House',
evidence ['dist 14.0m', "name-sim 1.00 'Sipple House'"]. NRHP point [-75.51737473899993, 39.240838335000035] (never the anchor).
Anchor = footprint ring vertex-mean (-75.51735532857143, 39.2410555), unverified.
No Mapillary used; NPS photos sufficient. Cache: cache-K5 (Text/Photos PDFs, extracted text, photo sheets).

Form modelled: 2-story Second Empire house, mansard central bay, bow windows, bracketed porches, rear el.
Footprint problem: east porch within main-block outline (inset overlay); bow/mansard bay splits inferred.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.8 m. Eave 6.4/ridge 9.2m, mansard bay top 9.8m from Photo 1 proportions; Overture height 4.52m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

- east porch within main-block outline (inset overlay); bow/mansard bay splits inferred.
- Anchor unverified; heights from photo proportions, not measured.
- Judge review pending (held).

## Judge reviews

# Judge — 82002315 Sipple House (KJ12, separate critical judge, did not sculpt)
Final scores: 4.0/4.0/3.5/3.5/4.0 = 3.8
Verdict: PASS
Largest discrepancy: Central mansard bay reads as a hip-roofed tower and bow-front windows are squared, losing the concave mansard/bow curvature.
footprintProblem: none
Justification: Massing/roof 4.0 — 2-story gable main block, projecting central bay, 1-story rear el and east porch match Photos 1-2; mansard curvature simplified. Openings/bays 4.0 — balanced 3-bay facade, paired segmental/round-arch sash, centre Empire door, dormer sash, regular rhythm. Features 3.5 — bracketed box cornice, distyle/tetrastyle porches, paired-pot gable chimneys present; sawnwork/bow detail coarse. Materials/color 3.5 — pale clapboard/grey roof plausible vs B&W photos; chimneys wall-coloured rather than brick/terra-cotta emphasis. Footprint fit 4.0 — exact-name footprint, stepped outline fits main+el, model fills it (east porch inset overlay noted).
Identity: Confident — exact name 'Sipple House', 14 m, Denny/Front corner form matches; Alexander Laws House pages correctly excluded.
