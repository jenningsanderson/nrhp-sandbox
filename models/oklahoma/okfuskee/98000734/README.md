---
nrhp_ref: '98000734'
name: Okemah Armory
state: oklahoma
county: okfuskee
city: Okemah
address: 405 North 6th St.
gers_id: c2a3f6da-f031-4920-a337-4e10b5f8fc72
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.30770376
lat: 35.43583412
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000734.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000734.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000734
sculpt: sculpt.py
anchor:
  lon: -96.30770376
  lat: 35.43583412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007026a60bb11358c07f5d972bcdb74140a5c63a0bb11358c0cc22b9a1ceb741406d2b07c4b51358c08a613da4ceb74140620a20c6b51358c00147a753c3b741400beb6b02b11358c043082351c3b741400beb6b02b11358c04edeb6a5c4b741408386fe09ae1358c0b91ee0a4c4b741405a075108ae1358c056dee929cdb741407026a60bb11358c07f5d972bcdb74140
  bbox:
  - -96.3079696
  - 35.4356481
  - -96.3074971
  - 35.4359937
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 98000734 — Okemah Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + 6 photos viewed: WPA 1935-37 one-story native stone armory 109x130ft, west barrel-roof drill hall + east flat-roof office/garage section, east facade 3 bays with parapeted centered arched recessed entry between massive pilasters, flanking bays pairs of 15-light + 10-light windows, gun-slit recessed lines, corner pilasters rising as 'towers', stone coping, fortress/Art Deco vertical emphasis. Barrel roof approximated as low gable (no barrel primitive).

## Match decision

Chosen GERS `c2a3f6da-f031-4920-a337-4e10b5f8fc72` v4, score 90.0, dist 0.0 m,
area 1478.1 m², sources Microsoft ML Buildings. score 90 point-in-footprint; L footprint west drill 26.4x38.1m + east admin 16.4x28.8m (E-W total 42.8m vs nomination 33.2m - footprint larger, flagged).
Anchor = footprint ring vertex-mean (-96.30770376, 35.43583412), never the NRHP point
(-96.30757428399994, 35.43582906800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -24.1..18.7 m, v -20.6..17.6 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): segmented barrel roof replaces gable over drill hall, gun-slit recesses, massive entry pilasters + coping, corner tower caps. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 6.0 m / total 8.8 m from nomination form and photo
proportion. Palette WALL [0.62, 0.52, 0.42, 1] / ROOF [0.4, 0.38, 0.36, 1] / ACCENT [0.2, 0.22, 0.25, 1],
texture stone. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 98000734 Okemah Armory
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: footprint E-W larger than 109x130ft nomination and barrel drill-hall roof approximated as gable; gun-slit lines weak.
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Native stone west drill hall + east admin, arched recessed entry, massive pilasters/corner towers and multi-light windows present. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: corner pilaster towers present; windows regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: too-big footprint unchanged; segmented barrel roof/gun-slits/entry pilasters now present.
footprintProblem: too-big
