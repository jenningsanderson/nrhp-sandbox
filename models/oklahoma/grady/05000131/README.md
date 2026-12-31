---
nrhp_ref: '05000131'
name: Grady County Courthouse
state: oklahoma
county: grady
city: Chickasha
address: 326 W. Choctaw Ave.
gers_id: f7105f03-3fe5-42f0-a76f-0d35ebb9481f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.93568284
lat: 35.05261258
eave_height_m: 13.5
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000131
sculpt: sculpt.py
anchor:
  lon: -97.93568284
  lat: 35.05261258
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002ccd5257e37b58c05ab1097ab9864140c910b68ee07b58c05ab1097ab9864140c910b68ee07b58c09888b7cebf8641402ccd5257e37b58c09888b7cebf8641402ccd5257e37b58c05ab1097ab9864140
  bbox:
  - -97.9357508
  - 35.0525353
  - -97.9355809
  - 35.0527285
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000131 — Grady County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

1934-35 three-story Texas shellstone Art Deco/Classical Revival courthouse, partial above-grade basement, flat roof, fluted pilasters, ornamented cornice, relief panels above doors/windows, central double aluminum glazed doors south, dark three-pane hung windows with stone sills, wide shellstone chimney west side of north elevation. Photos 1-2 viewed (south and southwest).

## Match decision

Chosen GERS `f7105f03-3fe5-42f0-a76f-0d35ebb9481f` v1, score 90.0, dist 0.0 m,
area 330.7 m², Overture height None, sources ['OpenStreetMap'].
score 90 point-in-footprint but OSM footprint split into three identical 15.5x21.4m parts side by side (cand0/1/3); chosen central GERS, model spans full 46.5m three-part width, footprint_problem complex/split, identity confident. Anchor = footprint ring vertex-mean (-97.93568284, 35.05261258), never the NRHP point [-97.93559579799995, 35.05260455800004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 46.5×21.4 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): relief panels over front windows, fluted pilaster strips + capitals, dentil cornice row, basement plinth; split-footprint full-width mass retained and flagged. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 13.5 m / total 14.2 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 05000131 Grady County Courthouse
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: split OSM footprint (three parts) modelled as full width; relief panels, fluted pilasters and cornice ornament thin vs photo.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story shellstone block, basement, dark three-pane windows, central doors and west chimney present. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: chimney present; windows regular ranked, no spurious dormers; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: split footprint modelled full-width unchanged; relief/pilasters/cornice improved, mean below pass bar.
footprintProblem: complex
