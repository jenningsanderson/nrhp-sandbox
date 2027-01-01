---
nrhp_ref: '94000487'
name: Sulphur Armory
state: oklahoma
county: murray
city: Sulphur
address: 500 W. Wynnewood Ave.
gers_id: 1ad674f6-fdf3-48c2-8b55-eaa4af1f9686
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.97274948
lat: 34.51037788
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000487.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000487.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000487
sculpt: sculpt.py
anchor:
  lon: -96.97274948
  lat: 34.51037788
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000027ea16cb3e3e58c0a7cd380d5141414027ea16cb3e3e58c01acc159458414140ee00f4a0453e58c01acc159458414140ee00f4a0453e58c0a7cd380d5141414027ea16cb3e3e58c0a7cd380d51414140
  bbox:
  - -96.9729998
  - 34.510286
  - -96.9725826
  - 34.5105157
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000487 — Sulphur Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + 3 photos viewed: WPA 1935-37 single-story native (grey limestone, grey brick inserts) stone armory, barrel-roofed drill hall axis parallel Wynnewood Ave (north portion) + slightly narrower flat-roofed administrative/garage section south, rolled asphalt roofs, concrete coping, Art Deco geometric/vertical detailing, fortress-like corner pilasters, narrow multi-light windows, garage doors south. Barrel approximated as low gable.

## Match decision

Chosen GERS `1ad674f6-fdf3-48c2-8b55-eaa4af1f9686` v2, score 90.0, dist 0.0 m,
area 971.7 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, margin 75.9; footprint 38.3x25.4m/972m2 vs nomination 145x122ft (44.2x37.2m) - footprint smaller than nomination, flagged.
Anchor = footprint ring vertex-mean (-96.97274948, 34.51037788), never the NRHP point
(-96.97286675999999, 34.51030406700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -23.0..15.3 m, v -10.2..15.2 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): segmented barrel roof replaces low gable over drill hall, Art Deco vertical pilasters/fins with stepped caps, coping band, corner caps. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 5.6 m / total 8.4 m from nomination form and photo
proportion. Palette WALL [0.7, 0.62, 0.5, 1] / ROOF [0.4, 0.38, 0.36, 1] / ACCENT [0.2, 0.22, 0.25, 1],
texture stone. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 94000487 Sulphur Armory
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: footprint smaller than 145x122ft nomination and barrel drill hall approximated as low gable; Art Deco vertical detail thin.
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Native stone drill hall + narrower admin/garage section, corner pilasters, narrow windows/garage doors present. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: corner pilasters present; openings regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: too-small footprint unchanged; segmented barrel roof/Deco pilasters now present.
footprintProblem: too-small
