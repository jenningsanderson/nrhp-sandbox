---
nrhp_ref: '89001749'
name: US Post Office--Lisbon
state: north-dakota
county: Ransom
city: Lisbon
address: 17 W. Fourth Ave.
gers_id: 10f2bd6b-3419-4558-9e4a-c513aed1dbca
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Copper roof still
  reads as a broad pyramid over the whole block in render, not a confined front section with flat rear;
  eagle/letters small.
lon: -97.6826827
lat: 46.4422829
eave_height_m: 4.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001749
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Copper roof still
    reads as a broad pyramid over the whole block in render, not a confined front section with flat rear;
    eagle/letters small.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.6826827
  lat: 46.4422829
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007b8670ccb26b58c0e1a183899a38474071d35570ae6b58c0ab18f89b9a384740954d147cae6b58c0cc666902a038474069609ad8b26b58c002f0f4ef9f3847407b8670ccb26b58c0e1a183899a384740
  bbox:
  - -97.6827909
  - 46.4422161
  - -97.6825219
  - 46.4423831
publishable: false
---

# 89001749 — US Post Office--Lisbon

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Starved Classicism brick post office set back 15ft from Fourth Ave, 20ft along Oak St, side yard east; face brick, limestone water table/sills/headers, 12/12 wood sash, polished granite front steps, wide Colonial wood frieze, bronze letters and cast-aluminum eagle over front door, copper-strip front roof section, flat rear roof, loading area. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `10f2bd6b-3419-4558-9e4a-c513aed1dbca` v3, score 35.6, dist 19.0m,
area 374.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassignment by name convergence: Overture 'United States Postal Office' 374.5m2 score 35.6 chosen; nearest True Value 575.9m2 and Gazette footprints rejected as later commercial blocks.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.6826827, 46.4422829), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 5.8m. Eave 4.6m single story; hipped front roof total 5.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Copper-strip roof confined to the front section with flat rear roof (was a broad pyramid over the whole block); Colonial frieze, bronze-letter field, eagle medallion with wings, 12/12 sash muntin grids and limestone sills, granite landing and wider steps. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
