---
nrhp_ref: '80002921'
name: Welsh House
state: north-dakota
county: Morton
city: Mandan
address: 208 5th Ave., NW
gers_id: 035500bb-d817-4a6e-b49a-d3c4bc2126d1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Polygonal dormers
  and full west Ionic porch remain on far/sparse elevations; leaded glass only as muntin grids.
lon: -100.8972787286
lat: 46.8272555429
eave_height_m: 6.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002921.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002921.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002921
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Polygonal dormers
    and full west Ionic porch remain on far/sparse elevations; leaded glass only as muntin grids.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -100.8972787286
  lat: 46.8272555429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000075ea25216c3959c0261e5036e569474085a5cbac6f3959c0a95ec834e469474097416b346f3959c0ab6a381be16947407bc102f36b3959c009b5f006e2694740872705276c3959c0a94a5b5ce369474093ecc7dc6b3959c032005471e369474075ea25216c3959c0261e5036e5694740
  bbox:
  - -100.8974411
  - 46.8271822
  - -100.8972084
  - 46.8273075
publishable: false
---

# 80002921 — Welsh House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Two-story wood-frame house, hipped roof, prominent polygonal dormers east/west/south slopes, rusticated concrete foundation, small screened rear porch east, west facade full porch with paired Ionic columns, spindled balustrade, leaded-glass windows. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `035500bb-d817-4a6e-b49a-d3c4bc2126d1` v2, score 39.4, dist 0.6m,
area 174.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: score 39.4 >=34, 0.6m from NRHP point, 174.7m2; rival house footprint 4.6m south noted, nearest chosen.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-100.8972787286, 46.8272555429), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.2m, total 8.9m. Eave 6.2m two stories; hipped ridge total 8.9m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Leaded-glass muntin grids on south windows, west upper windows over the porch, balustrade above the west porch, rusticated foundation and eave bands. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
