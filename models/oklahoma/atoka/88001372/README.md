---
nrhp_ref: '88001372'
name: Atoka Armory
state: oklahoma
county: atoka
city: Atoka
address: Ohio and C Sts.
gers_id: 3636b111-f50e-4496-9e8c-a17c4f9104a6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held nearest assumptive, footprint
  shape differs
lon: -96.1227588
lat: 34.38805235
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001372
sculpt: sculpt.py
anchor:
  lon: -96.1227588
  lat: 34.38805235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f6f29606d90758c0617ab1e6b6314140d0f30247dd0758c0e3aeb9feb83141400aa41f68e00758c03f9358ada7314140ef9c1cf4db0758c04ceb257ca5314140f58a02d8db0758c0b1dea815a63141404f1ebbb0da0758c088a7b283a5314140efd0668bda0758c063416150a631414054d5bac3dc0758c0fe75b867a73141406c48371ddc0758c05b2aca00ab3141407f7a7df7d80758c05c300274a9314140a35698bed70758c058d06a37b0314140a852b307da0758c05840fc57b1314140f6f29606d90758c0617ab1e6b6314140
  bbox:
  - -96.1230717
  - 34.3878627
  - -96.122543
  - 34.3884581
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held nearest assumptive, footprint
    shape differs
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001372 — Atoka Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): tall casement rows with vertical friezes all faces, centre entries, north garage arches, art-deco roof extensions, trim band, deepened sandstone + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 2/2/2/3/2 = 2.2, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (front NW, side). 1936 WPA Atoka Armory single-storey rectangular 198x120ft rusticated/coursed native sandstone auburn+buff, 18in walls, high-ceiling central portion arched roof, flat either side, parapets all sections, pilasters at doorways, vertical friezes above casement windows, garage entrances through segmental arches, art-deco roof extensions/vertical lines.

## Match decision

Chosen GERS `3636b111-f50e-4496-9e8c-a17c4f9104a6` v4, score 28.4, dist 11.6 m,
area 1796.0 m², sources Microsoft ML Buildings. nearest score 28.4 dist 11.6m area 1796m2 margin 13.1; bbox 49x66m diagonal vs documented 60.4x36.6m, nearest <=25m assumptive, identity_held.
Anchor = footprint ring vertex-mean (-96.12275880, 34.38805235), never the NRHP point
(-96.12312932399999, 34.388133647000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 74°,
   u -30.0..30.0 m, v -18.0..18.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 6.8 m / total 9.2 m from nomination form and photo
proportion. Palette WALL [0.56, 0.42, 0.31, 1] (deepened stage-5) / ROOF [0.4, 0.38, 0.36, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture stone. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 88001372 Atoka Armory
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: assumptive identity_held (score 28.4, 11.6m, diagonal bbox vs 198x120ft); arched central roof, segmental garage arches, pilasters/friezes barely read in low slab
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Rectangular sandstone armory mass with parapets suggested, auburn/buff stone pale, art-deco extensions lost.
Regression/detail check: Casements/garages regular where visible, no spurious dormers/chimney; arched roof flattened.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/3/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: assumptive identity_held (score 28.4, 11.6m, diagonal bbox vs 198x120ft); arched central roof, segmental garage arches, pilasters/friezes barely read in low slab
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): tall casement rows with vertical friezes all faces, centre entries, north garage arches, art-deco roof extensions, trim band, deepened sandstone + dark glass; addressing judge lar…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
