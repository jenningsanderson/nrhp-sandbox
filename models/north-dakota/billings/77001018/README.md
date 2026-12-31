---
nrhp_ref: '77001018'
name: Von Hoffman House
state: north-dakota
county: Billings
city: Medora
address: Broadway and 5th St.
gers_id: 58810346-bc6b-4c96-9fa2-18e53e7ce01b
status: finished
held_reason: null
lon: -103.52176486
lat: 46.91398516
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001018
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -103.52176486
  lat: 46.91398516
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009d6e8f9463e159c03efc4685fb7447409d6e8f9463e159c024d6e253007547402549c62066e159c0068f256200754740a8cbbd1b66e159c020b58993fb7447409d6e8f9463e159c03efc4685fb744740
  bbox:
  - -103.5218584
  - 46.9139258
  - -103.5217029
  - 46.9140742
publishable: true
---

# 77001018 — Von Hoffman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1.5-story common-bond brick residence c.38x48ft, wood-shingled hip-gabled roof over broad fascia, 1-story front porch with hipped roof and pierced wooden posts, double-leaf front/rear doors, 2/2 double-hung sash with double brick-header arches, brick chimney. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `58810346-bc6b-4c96-9fa2-18e53e7ce01b` v3, score 115.0, dist 0.0m,
area 192.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint, name-sim 1.00 'Von Hoffman House', score 115.0, 192.8m2.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-103.52176486, 46.91398516), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.2m, total 7.4m. Eave 4.2m 1.5 stories; hip-gable ridge total 7.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Front hip-gable gablet with window, double-header arch emphasis on front/side windows, pierced porch posts (paired slender columns + brackets) with rails, broad fascia band. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
