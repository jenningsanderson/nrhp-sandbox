---
nrhp_ref: '81000469'
name: Old Washington County Courthouse
state: oklahoma
county: washington
city: Bartlesville
address: 400 Frank Phillips Blvd.
gers_id: 3ab20a53-af67-45d9-afec-6697f3ff0140
overture_version: 2
status: finished
held_reason: null
lon: -95.97155408
lat: 36.75044932
eave_height_m: 11.8
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000469.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000469.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000469
sculpt: sculpt.py
anchor:
  lon: -95.97155408
  lat: 36.75044932
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000fb496bc22cfe57c0c7f143a51160424040e7244a31fe57c0b5801a0813604240bd789a2732fe57c01e92b5e10b604240d17f6a172efe57c0fba765b50a604240effa71a02cfe57c0eedf06c60b6042401361c3d32bfe57c03bd33a600d6042408a07ef062cfe57c01667b1b90f604240fb496bc22cfe57c0c7f143a511604240
  bbox:
  - -95.9718112
  - 36.7503268
  - -95.971425
  - 36.7505808
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000469 — Old Washington County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

Old Washington County Courthouse Second Renaissance Revival: buff brick/reinforced concrete/stone, rusticated stone raised basement, stone pediments over ground entrances, two curved staircases to first-floor main entrance, monumental stone arch terminating over third-floor windows with electrified bosses, belt entablature below top windows, east curved wall six pilasters, brick/stone cornice+low parapet following arch. Photos viewed.

## Match decision

Chosen GERS `3ab20a53-af67-45d9-afec-6697f3ff0140` v2, score 90.0, dist 0.0 m,
area 719.2 m², Overture height 11.599279403686523, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 90 point-in area 719.2 h11.60 margin 89.8; 34.4x28.1m fits. Anchor = footprint ring vertex-mean (-95.97155408, 36.75044932), never the NRHP point [-95.97159906699994, 36.750495142000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.4×28.1 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): prouder monumental arch with voussoir blocks and bosses, stepped curved staircases, prouder east pilasters with capitals, entrance pediments. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 11.8 m / total 14.6 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 81000469 Old Washington County Courthouse
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/2.5/3.5/4.5 = 3.30
Verdict: HELD
Largest discrepancy: signature monumental stone arch, curved staircases and east curved wall/pilasters barely read; render is plain buff box.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Buff brick/stone block, rusticated basement, belt entablature, cornice/parapet and footprint/height fit. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: arch-following parapet weak; windows regular, awnings simplified; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3.5/3.5/4.5 = 3.50
Verdict: PASS
Largest discrepancy: monumental arch/curved stairs/pilasters now read; massing still plain buff box.
footprintProblem: none
