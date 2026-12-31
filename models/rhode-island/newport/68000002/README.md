---
nrhp_ref: '68000002'
name: Chateau-sur-Mer
state: rhode-island
county: Newport
city: Newport
address: 424 Bellevue Ave.
gers_id: cfd1988a-6e50-47a4-bc9d-978dda8c1371
overture_version: 2
status: finished
lon: -71.305354
lat: 41.4712458
eave_height_m: 11.5
total_height_m: 18.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/68000002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/68000002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/68000002
sculpt: sculpt.py
anchor:
  lon: -71.305354
  lat: 41.4712458
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000029db76908dd351c0eeefc74851bc444041ef32688dd351c0a80183a44fbc4440e25cc30c8dd351c09cf7a4b84fbc44407cc564bb8cd351c003e32a604cbc444026d4c21b88d351c097e4805d4dbc4440de697c7088d351c0f46a80d250bc4440c1b22d5e87d351c0a7cd380d51bc4440264a8caf87d351c0c364aa6054bc44405b5d4e0988d351c0642e5f4d54bc44406ddf484588d351c045f5d6c056bc444017e64efa8cd351c0337678be55bc4440e8058eba8cd351c06ac3bc2253bc44407678be558dd351c0be93050253bc444059ece52d8dd351c077a5c05d51bc444029db76908dd351c0eeefc74851bc4440
  bbox:
  - -71.3055154
  - 41.4710808
  - -71.3051372
  - 41.4713975
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 783ccb3d-2719-4799-9c8f-a91d703a1657
  judge_agent: 6d30f998-e2da-467f-b2d9-0ae56d16aea7
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 68000002 — Chateau-sur-Mer

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone exit 0 and hash-equal 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: buff Fall River granite, 'rock-faced ashlar walls', 'high mansard roof' with bold metal crest ornament, remodelled/enlarged after 1870 by Hunt, attendant lodge/stable separate. Photos (west front): 3-story main block, tall square tower at north-west with mansard cap and dormer, arched entrance, side porch/veranda south, mansard dormers, chimneys, bay window.

## Match decision

confident score 73.4 dist 16.3 m, name 'Chateau-sur-Mer Mansion', polygon-overlap 1.00, area 811.2 m2 mansion plan; lodge/stable excluded (one-of-several).
Chosen GERS cfd1988a-6e50-47a4-bc9d-978dda8c1371 (Overture version 2, release 2026-12-16.0),
score 73.4, dist 16.3 m, area 811.2 m2,
evidence ['dist 16.3m', 'polygon-overlap 1.00 of footprint', "name-sim 0.79 'Chateau-sur-Mer Mansion'"], Overture name 'Chateau-sur-Mer Mansion'.
Anchor = footprint ring vertex-mean (-71.30535401, 41.47124579), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor on every
   material, panelized walls/roofs, opening planes proud of walls.
Heights: eave 11.5 m, total 18.5 m — 3-story granite mansion + tower, high mansard; Overture h11.2 is eave-scale.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks. Held, publishable false, awaiting independent judge.

## Judge reviews

# JUDGE — 68000002 Chateau-sur-Mer (Newport tranche N3, independent judge)

Final scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: High mansard reads as a shallow hip roof; bold metal crest ornament absent and arched entrance renders as a blank pale arch.
footprintProblem: one-of-several

Scores are Massing/Openings/Features/Materials/Footprint-fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Method: candidate hash verified = rounds/stage-3.gltf; README match/evidence and nomination Section 7 + photos in cache-newport-3 read; own z-buffer renders at az 0/90/180/270 + iso 35/215 (cache-newport-3/judge-renders/68000002-z.jpg) compared with nomination photos. Judge did not sculpt this model.

Identity confident: name 'Chateau-sur-Mer Mansion', 811 m2 mansion plan; lodge/stable correctly excluded (one-of-several). Candidate hash = rounds/stage-3.gltf (md5 5b274549...).
Massing/roof 3.5: 3-storey main block, tall NW tower, south veranda and chimneys match west-front photo; roof pitch too shallow for the documented high mansard and tower cap is a plain pyramid.
Openings/bays 3.5: regular tall windows, mansard dormers on the west slope; dormers missing on other slopes, entrance arch blank/pale instead of dark recessed.
Features 3: tower, dormers, porch, string courses present; crest ornament, porte-cochere and rock-faced texture absent (bands/blocks only).
Materials 3.5: buff granite walls/trim, dark roof — right family, a little flat/saturated.
Footprint fit 4: model fills the named mansion footprint; ancillary buildings flagged, not modelled.
Passes at the bar; largest discrepancy above is the first fix if iterated.
