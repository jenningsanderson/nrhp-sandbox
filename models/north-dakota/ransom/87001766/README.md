---
nrhp_ref: '87001766'
name: Bradford Hotel
state: north-dakota
county: Ransom
city: Lisbon
address: 18 Fourth Ave. W.
gers_id: 30acd565-a5b4-4ad4-b361-455f22b7c697
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Basement area wells/iron
  fences and corbel still barely legible; identity remains ambiguous-rival, footprint capped.
lon: -97.6826379333
lat: 46.4427187333
eave_height_m: 10.5
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001766.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001766.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001766
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Basement area
    wells/iron fences and corbel still barely legible; identity remains ambiguous-rival, footprint capped.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.6826379333
  lat: 46.4427187333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008e8aa482af6b58c0fb01b452ad384740c99c1d5fb16b58c0d1820651ad3847406a7ddb5db16b58c04991c6b2aa38474027e43911b36b58c0b5d1efb1aa38474093246310b36b58c03918a023a83847404ea14ed4ad6b58c021d6d127a8384740adc090d5ad6b58c09d8f21b6aa3847402f6b6281af6b58c0731074b4aa3847408e8aa482af6b58c0fb01b452ad384740
  bbox:
  - -97.6828044
  - 46.4426312
  - -97.6824847
  - 46.4427894
publishable: false
---

# 87001766 — Bradford Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Three full stories over partially raised basement, rectangular T-shaped 12,320sqft brick hotel, symmetrical window locations, flat roof with parapet and small corbel, high basement windows in concrete area wells with wrought-iron spindle fences, stone trim. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `30acd565-a5b4-4ad4-b361-455f22b7c697` v2, score 35.2, dist 4.8m,
area 290.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: held ambiguous: nearest 290.1m2 T-plan footprint 4.8m from point chosen over 276.4m2 rival 5.4m NE; three-story T form converges, identity not certain.
Status: held pending judge. Held: score 35.2 but rival footprint 34.6 within 5.4m; identity ambiguous, nearest chosen.
Anchor = footprint ring vertex-mean (-97.6826379333, 46.4427187333), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.5m, total 11.2m. Eave 10.5m three stories over raised basement; parapet total 11.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Removed floating rectangular bands; solid flat roofs over front bar and rear stem of the T-plan, corbel/basement courses following the T outline (prism), regular rear-stem windows, basement area wells with iron spindle rail fences, stone lintels. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
