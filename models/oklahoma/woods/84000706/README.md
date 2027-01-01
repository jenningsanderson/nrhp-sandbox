---
nrhp_ref: '84000706'
name: I.O.O.F. Hall
state: oklahoma
county: woods
city: Alva
address: 527 Barnes St.
gers_id: 0bfdc1fa-a1c2-4457-a449-9240e0d025e5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged footprint, NW sub-block
  inferred
lon: -98.66637795
lat: 36.8033454
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000706
sculpt: sculpt.py
anchor:
  lon: -98.66637795
  lat: 36.8033454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000026ec91bca9aa58c047d6d0bcd26642407aeaecbfa9aa58c06d4892d6ce6642407cff3053a4aa58c049ced3cace6642402901d64fa4aa58c0232e008dd2664240893d59d6a2aa58c0d02fa589d26642402a1e17d5a2aa58c005e10a28d4664240bf11386da1aa58c0b1e2af24d466424019158266a1aa58c0b9ce75d0db66424025fd625babaa58c0d74345e6db66424061b9ef62abaa58c09ad42bc0d266424026ec91bca9aa58c047d6d0bcd2664240
  bbox:
  - -98.6667106
  - 36.8031858
  - -98.6661011
  - 36.8035858
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged footprint, NW sub-block
    inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000706 — I.O.O.F. Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): red-brick lower / white-painted upper storey, 6 arched upper windows in two groups of three with sills + pilasters, entry, side arched windows, dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/3/2/2/2 = 2.4, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (from NE, Otasco). 1905 two-storey commercial I.O.O.F. Hall, red brick with upper storey painted white, flat roofline frieze like adjoining territorial buildings, six upper windows semi-elliptical arches flat contrasting sills framed in groups of three by pilaster strips, lower levels glass storefront with sign band (lettering not modelled).

## Match decision

Chosen GERS `0bfdc1fa-a1c2-4457-a449-9240e0d025e5` v4, score 35.9, dist 4.1 m,
area 2025.4 m², sources Microsoft ML Buildings. score 35.9 dist 4.1m area 2025m2 merged block; modelled as NW sub-block (20m Barnes front) at NRHP point west edge, merged mass excluded, identity_held.
Anchor = footprint ring vertex-mean (-98.66637795, 36.80334540), never the NRHP point
(-98.66675589799996, 36.80349843400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -29.0..-9.0 m, v 8.0..26.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.8 m / total 8.6 m from nomination form and photo
proportion. Palette WALL [0.5, 0.26, 0.19, 1] (deepened stage-5) / ROOF [0.34, 0.32, 0.31, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 84000706 I.O.O.F. Hall
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: merged block 2025m2 identity_held, NW sub-block modelled; six arched upper windows in groups of three, white-painted upper storey and glass storefront/sign band not readable
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-storey commercial mass with frieze present, openings coded on front hidden in render, red/white materials not differentiated.
Regression/detail check: Upper windows regular grouped three, sign band blank, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/2.5/2 = 2.60
Verdict: HELD
Largest discrepancy: merged block 2025m2 identity_held, NW sub-block modelled; six arched upper windows in groups of three, white-painted upper storey and glass storefront/sign band not readable
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): red-brick lower / white-painted upper storey, 6 arched upper windows in two groups of three with sills + pilasters, entry, side arched windows, dark glass; addressing judge larges…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
