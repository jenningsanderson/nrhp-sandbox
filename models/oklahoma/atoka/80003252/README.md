---
nrhp_ref: '80003252'
name: Old Atoka State Bank
state: oklahoma
county: atoka
city: Atoka
address: Court and Ohio Sts.
gers_id: 4001ed9b-e682-4762-a462-adb734d90990
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged footprint, sub-block inferred
lon: -96.12545037
lat: 34.38502922
eave_height_m: 7.8
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003252
sculpt: sculpt.py
anchor:
  lon: -96.12545037
  lat: 34.38502922
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000cd881c6cfb0758c0b8b9e7af463141409cd0da230a0858c0e3bd0fac4f314140e9818fc10a0858c019479b994f3141404db791570c0858c0e18e818648314140246c2eed0a0858c064fd0ba94731414000ad54ab0a0858c0e1eaa5ce483141406cabfead090858c05278753348314140c63b1b4d090858c0bce078e349314140cd8ef925070858c099c8169348314140de8321bc070858c0a796adf5453141402bb92f0cfd0758c01b98816f3f314140cd881c6cfb0758c0b8b9e7af46314140
  bbox:
  - -96.1257533
  - 34.3847484
  - -96.1247206
  - 34.3852439
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged footprint, sub-block
    inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003252 — Old Atoka State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): eyebrow windows both storeys N/S, plate glass W, cropped-corner entry door, date-stone disc, cornice dentils, aluminium band, deepened brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/3/3/2/2 = 2.6, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (front north, oblique). Two-storey red-brick Old Atoka State Bank approx 110x50ft, eyebrow windows both storeys except large plate glass east rear/west south, ornamental toriole-like brick cornice, cropped SE corner recessed entry with modified Tuscan columns supporting domed arch, inlaid date stone, porch-like brick above, large eyebrow windows flanking entry east/south, cut-stone horizontal lines below windows, apparent western/northern units with plate glass + entries, basement, 1950s aluminium facade/overhang south+east and pink paint (modelled brick with aluminium band).

## Match decision

Chosen GERS `4001ed9b-e682-4762-a462-adb734d90990` v2, score 36.4, dist 3.6 m,
area 2240.9 m², sources OpenStreetMap, Microsoft ML Buildings. score 36.4 dist 3.6m area 2241m2 merged block margin 16.4; documented 33.5x15.2m modelled as sub-block at NRHP point, merged mass excluded, identity_held.
Anchor = footprint ring vertex-mean (-96.12545037, 34.38502922), never the NRHP point
(-96.12508101099996, 34.38511460600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -16°,
   u 8.0..41.5 m, v -14.0..1.2 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.8 m / total 8.7 m from nomination form and photo
proportion. Palette WALL [0.48, 0.27, 0.21, 1] (deepened stage-5) / ROOF [0.34, 0.32, 0.31, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 80003252 Old Atoka State Bank
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/3/2/2 = 2.6
Verdict: HELD
Largest discrepancy: merged block 2241m2 identity_held; eyebrow windows, ornamental brick cornice, date stone and aluminium facade band barely read, red brick pale
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-storey bank mass with cropped corner recessed entry drum/columns present, plate glass coded, but merged footprint dominates.
Regression/detail check: Eyebrow windows regular where visible, corner drum present, no spurious dormers/chimney; signage absent.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2 = 2.90
Verdict: HELD
Largest discrepancy: merged block 2241m2 identity_held; eyebrow windows, ornamental brick cornice, date stone and aluminium facade band barely read, red brick pale
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): eyebrow windows both storeys N/S, plate glass W, cropped-corner entry door, date-stone disc, cornice dentils, aluminium band, deepened brick + dark glass; addressing judge largest…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
