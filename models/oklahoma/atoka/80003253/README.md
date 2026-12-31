---
nrhp_ref: '80003253'
name: Pioneer Club
state: oklahoma
county: atoka
city: Atoka
address: 1st and Mississippi Sts.
gers_id: 7ab82320-5bb8-498e-81e1-f961a267d1cd
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged footprint, placement inferred
lon: -96.12841081
lat: 34.38467466
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003253
sculpt: sculpt.py
anchor:
  lon: -96.12841081
  lat: 34.38467466
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000eaed2aff350858c0df933df83f314140f6dd639f360858c0f12c4146403141405b8f673c360858c0a818e76f42314140e926d64e390858c05a1943ef43314140be73deb53a0858c0d581621a3c31414084d72e6d380858c029102cfd3a314140183845ec380858c0ba32a83638314140438c7c03380858c03d2b69c537314140b4475e8c370858c0dc5e775f3a31414061a8c30a370858c0423e8d203a314140eaed2aff350858c0df933df83f314140
  bbox:
  - -96.1285834
  - 34.3845145
  - -96.1282957
  - 34.3848857
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged footprint, placement
    inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003253 — Pioneer Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): three fanlight doors on east porch front, shuttered windows N/S, rear windows, open porch (solid porch wall removed) with rail, dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/2/2/3/2 = 2.4, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (frontal west, oblique). 1905 Pioneer Club facing east, 57x33ft, combination hipped-gabled roof, recessed central entryway, three doors with fanlights (wings + centre), porch roof on four small Tuscan columns, wood porch floor, lap siding entire structure, shuttered windows in photo.

## Match decision

Chosen GERS `7ab82320-5bb8-498e-81e1-f961a267d1cd` v4, score 27.1, dist 12.9 m,
area 621.6 m², sources Microsoft ML Buildings. nearest score 27.1 dist 12.9m area 622m2 merged footprint east of point; documented 17.4x10.1m modelled at SW edge near NRHP point, identity_held.
Anchor = footprint ring vertex-mean (-96.12841081, 34.38467466), never the NRHP point
(-96.12868774299994, 34.38456830200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -16°,
   u -22.0..-4.6 m, v -8.0..9.4 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 3.9 m / total 6.4 m from nomination form and photo
proportion. Palette WALL [0.9, 0.88, 0.82, 1] / ROOF [0.42, 0.4, 0.38, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture clapboard. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 80003253 Pioneer Club
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: merged footprint 622m2 identity_held, documented block modelled at SW edge; porch Tuscan columns, fanlight doors and shuttered windows barely read
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Hipped-gabled roof and recessed central entry/porch mass present, lap siding pale, but identity/footprint problem dominates.
Regression/detail check: Windows regular sparse, porch present, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: merged footprint 622m2 identity_held, documented block modelled at SW edge; porch Tuscan columns, fanlight doors and shuttered windows barely read
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): three fanlight doors on east porch front, shuttered windows N/S, rear windows, open porch (solid porch wall removed) with rail, dark glass; addressing judge largest discrepancy. F…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
