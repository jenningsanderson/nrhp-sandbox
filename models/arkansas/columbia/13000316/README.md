---
nrhp_ref: '13000316'
name: Rushton Clinic, The
state: arkansas
county: columbia
city: Magnolia
address: 219 N. Washington St.
gers_id: 4bf1acf2-8339-49f0-a3ea-eed8312fe2eb
overture_version: 4
status: held
held_reason: 'identity held: see README match decision'
lon: -93.2405758
lat: 33.26905466
eave_height_m: 4.0
total_height_m: 4.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000316
sculpt: sculpt.py
anchor:
  lon: -93.2405758
  lat: 33.26905466
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a35c7578634f57c0fb56900b73a24040472dded9684f57c0840c892073a2404024ca28e0684f57c09ebc23be6ea2404096e76624674f57c0f7bf6db76ea24040d7a8e221674f57c0f6e7476870a24040a8b75043654f57c04feb916170a240409d966945654f57c09eea35e26ea24040685bcd3a634f57c0cd6ed2d96ea24040aa1c4938634f57c020f12bd670a24040f75ad07b634f57c0b4b002d770a24040a35c7578634f57c0fb56900b73a24040
  bbox:
  - -93.2407761
  - 33.2690038
  - -93.2404309
  - 33.2691384
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000316 — Rushton Clinic, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; embedded nomination photos viewed where present)

1938 one-story Art Moderne Rushton Clinic: buff brick, stone/cast-concrete coping, roughly U-shaped plan legs facing south, metal casement windows, glass block at corners and flanking recessed main entrance with porthole door, flat metal canopy, brick terrace, cursive metal sign (lettering not modelled), awnings in photos. Section 7 + embedded photos viewed; Photos PDF invalid placeholder. Photos PDF in cache is an invalid placeholder for this tranche;
evidence is the Text PDF (Section 7 + embedded photo pages). Mapillary not used.

## Match decision

NRHP point is ~207m north at wrong block (candidates there rejected as wrong buildings); nomination coordinates 33.269105,-93.240580 fall in/4m from U-plan footprint 4bf1acf2, area 394.9m2, whose U notch matches Section 7 plan. Identity by nomination coordinates + U-plan convergence; identity_held for point error.
Chosen GERS `4bf1acf2-8339-49f0-a3ea-eed8312fe2eb` v4, area 394.9 m².
Anchor = footprint ring vertex-mean (-93.2405758, 33.26905466), never the NRHP point
(-93.24075852699997, 33.270967658000075). Frame u at 0°, 32.1×14.9 m footprint bbox
(centre offset u-2.58/v1.82 m from anchor, folded into frame transform).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows, porch/portico/dormers as documented.
3. Refinement: bands/cornices, chimneys, columns, steps, signage band
   (lettering not modelled) as documented.

Heights eave 4.0 m / total 4.45 m from storey count and photo
proportion. Palette wall [0.78, 0.68, 0.52, 1] roof [0.45, 0.42, 0.38, 1] accent [0.14, 0.34, 0.32, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 13000316 Rushton Clinic, The

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: rear facade height/slope and the porthole door are not distinctly modelled; east openings are regularised
footprintProblem: none

Identity: identity_held: NRHP point erroneous; nomination coordinates + U-plan convergence on 4bf1acf2-8339-49f0-a3ea-eed8312fe2eb.

Critique: U-plan with legs south, flat coping roof, east recessed entrance with canopy, glass-block accent panels flanking it, sign band (lettering omitted), awnings over leg ends and buff brick all match Section 7/photos. Openings are regular casement rhythm without invented complexity. Regression/detail: no regression; signage band present without fake lettering, no chimneys/dormers invented.
