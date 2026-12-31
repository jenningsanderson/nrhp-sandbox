---
nrhp_ref: '80002929'
name: Minot Carnegie Library
state: north-dakota
county: Ward
city: Minot
address: 105 2nd Ave., SE
gers_id: e193219b-c735-4bda-a06a-83eae9989a13
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Dentils/cartouche/transoms/steps
  added; pedimented Ionic portico still weak in side render and roof slab-like.
lon: -101.2911864
lat: 48.234682525
eave_height_m: 6.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002929.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002929.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002929
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Dentils/cartouche/transoms/steps
    added; pedimented Ionic portico still weak in side render and roof slab-like.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -101.2911864
  lat: 48.234682525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ff7e8c14a55259c0c46059c40b1e4840d5e8d500a55259c08b260637081e48401f060484a05259c05bd07b63081e4840499cba97a05259c0004bf8ef0b1e4840ff7e8c14a55259c0c46059c40b1e4840
  bbox:
  - -101.2913257
  - 48.2346257
  - -101.2910471
  - 48.2347393
publishable: false
---

# 80002929 — Minot Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Minot Carnegie Library Neo-Classical Revival, rectangular symmetrical, buff/brown brick white-painted late 1970s, sandstone elements, high brick foundation double sash windows, central stair/portico sandstone door surround tall narrow windows ancons entablature, pediment two Ionic sandstone columns brick sidewalls, dentiled cornice cartouche 1911 frieze Carnegie Library (sign board only), parapet, flanking large double-hung transom windows brick pilasters Ionic volutes, rear chimney. Section 7 read; Photos PDF fetched.

Chosen GERS `e193219b-c735-4bda-a06a-83eae9989a13` v2, score 39.3, dist 0.7m,
area 245.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: score 39.3 dist 0.7m, library footprint.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-101.2911864, 48.234682525), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 7.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Pedimented Ionic portico, dentiled cornice/cartouche, pilasters and tall transom windows barely legible; flat slab roof. Stage-5 fix: wall colour via baseColorFactor, dentiled cornice brackets, cartouche disc, Ionic column capitals, tall transom windows, parapet coping, sandstone door surround and central stair. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
