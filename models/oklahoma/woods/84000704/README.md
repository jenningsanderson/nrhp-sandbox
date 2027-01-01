---
nrhp_ref: '84000704'
name: Building at 500 Flynn Street
state: oklahoma
county: woods
city: Alva
address: 500 Flynn St.
gers_id: e5e95bde-b47a-47f7-b59f-240a11fcd885
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held nearest assumptive, side orientation
  inferred
lon: -98.66578508
lat: 36.8052049
eave_height_m: 7.8
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000704.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000704.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000704
sculpt: sculpt.py
anchor:
  lon: -98.66578508
  lat: 36.8052049
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a5106d6c9baa58c09b745b2217674240032a77fa9caa58c0ee72b625176742405c44ca059daa58c09b9f2cc60a67424033cb54779baa58c048a1d1c20a674240a5106d6c9baa58c09b745b2217674240
  bbox:
  - -98.6658339
  - 36.8050159
  - -98.6657363
  - 36.8053939
publishable: false
footprint_problem: wrong-building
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
    iteration continues; awaiting judge; identity_held nearest assumptive, side orientation
    inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000704 — Building at 500 Flynn Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): 16 upper windows (3 front + 13 long side) framed by pilaster strips, glass entrance, small high side windows both sides, deepened brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/3/2/2/2 = 2.4, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (from SE, Korner Cigar/Daisey Village). 1905 two-storey commercial building 500 Flynn, crenellated roofline, sixteen upper windows (three front, thirteen side) narrow rectangular framed by pilaster strips in groups of 1-3, cantilevered awning between storeys, glass entrance and small square windows front, eight very small high windows on side lower level. Modelled front at south end, long side east (side labelled north in nomination; footprint long axis N-S).

## Match decision

Chosen GERS `e5e95bde-b47a-47f7-b59f-240a11fcd885` v1, score 31.4, dist 8.6 m,
area 353.3 m², sources OpenStreetMap. score 31.4 dist 8.6m area 353m2 nearest, 8.5x41.7m long narrow store footprint fits 3-bay front + long side; nearest <=25m assumptive, identity_held.
Anchor = footprint ring vertex-mean (-98.66578508, 36.80520490), never the NRHP point
(-98.66574070099995, 36.80493794400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -4.3..4.3 m, v -20.9..20.9 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.8 m / total 8.7 m from nomination form and photo
proportion. Palette WALL [0.46, 0.24, 0.17, 1] (deepened stage-5) / ROOF [0.32, 0.3, 0.29, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 84000704 Building at 500 Flynn Street
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: assumptive nearest identity_held (score 31.4, 8.6m); sixteen upper windows in pilaster groups, crenellated roofline and awning barely read, brick pale
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long narrow two-storey commercial footprint 8.5x41.7m fits 3-bay front+long side, small high side windows coded, but facade hierarchy weak.
Regression/detail check: Upper windows regular grouped, crenellation tiny, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: assumptive nearest identity_held (score 31.4, 8.6m); sixteen upper windows in pilaster groups, crenellated roofline and awning barely read, brick pale
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): 16 upper windows (3 front + 13 long side) framed by pilaster strips, glass entrance, small high side windows both sides, deepened brick + dark glass; addressing judge largest disc…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
