---
nrhp_ref: '79001984'
name: Indian Citizen Building
state: oklahoma
county: atoka
city: Atoka
address: 115 N. Ohio Ave.
gers_id: f09ca466-f7f0-4153-8261-d7087db7581b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged footprint, west sub-block
  inferred
lon: -96.12451251
lat: 34.38574112
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001984.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001984.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001984
sculpt: sculpt.py
anchor:
  lon: -96.12451251
  lat: 34.38574112
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000023e1d638f60758c0e230e24c5d314140ca6a5fe5f50758c024c44b265d31414059709a99f40758c02cb011d2643141406f2d93e1f80758c0967439ca66314140bc3a6cc7f90758c0939b977961314140c242f7f6f80758c0b78b1f19613141408cfe863ff90758c076a2c96a5f314140f7dfefbcf90758c0ff85d4a35f3141400fc3fd36fa0758c0d66ebbd05c314140acf2f395f60758c054c4e9245b31414023e1d638f60758c0e230e24c5d314140
  bbox:
  - -96.1246469
  - 34.385594
  - -96.1243042
  - 34.3859494
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged footprint, west sub-block
    inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001984 — Indian Citizen Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): 4 arched upper windows over storefronts on west front, entry door, corbelled cornice + trim band, end windows, deepened pointed brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/3/2/2/2 = 2.4, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (front facing west, oblique). Indian Citizen/Atoka Citizen-Democrat two-storey rectangular pointed red brick 25x60ft, adjoined both sides, front facade four arched windows above two large storefront windows, flat parapet roofline with corbelled cornice in photo.

## Match decision

Chosen GERS `f09ca466-f7f0-4153-8261-d7087db7581b` v4, score 90.0, dist 0.0 m,
area 796.4 m², sources Microsoft ML Buildings. score 90 point-in 796m2 merged downtown block; documented 7.6x18.3m modelled as west-front sub-block at NRHP point, merged mass excluded, identity_held.
Anchor = footprint ring vertex-mean (-96.12451251, 34.38574112), never the NRHP point
(-96.12462796299997, 34.38564482800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -16°,
   u -14.0..-6.4 m, v -12.0..6.3 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.4 m / total 8.2 m from nomination form and photo
proportion. Palette WALL [0.46, 0.24, 0.17, 1] (deepened stage-5) / ROOF [0.32, 0.3, 0.29, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 79001984 Indian Citizen Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: merged downtown block 796m2 identity_held, west-front sub-block modelled; four arched upper windows/storefront on far front, corbelled cornice only a band, red brick pale
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-storey 25x60ft commercial proportion present, openings coded front, but merged footprint dominates.
Regression/detail check: Arched windows regular four on front, parapet present, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: merged downtown block 796m2 identity_held, west-front sub-block modelled; four arched upper windows/storefront on far front, corbelled cornice only a band, red brick pale
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): 4 arched upper windows over storefronts on west front, entry door, corbelled cornice + trim band, end windows, deepened pointed brick + dark glass; addressing judge largest discre…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
