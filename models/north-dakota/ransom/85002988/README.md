---
nrhp_ref: '85002988'
name: Ransom County Courthouse
state: north-dakota
county: Ransom
city: Lisbon
address: Fifth Ave. W
gers_id: f51a9cad-b065-4a77-9f43-f150b261b96c
status: finished
held_reason: null
lon: -97.68478246
lat: 46.44211932
eave_height_m: 11.5
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002988.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002988.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002988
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
  - 3
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.68478246
  lat: 46.44211932
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000060d9bbf5d06b58c02bf05f6a9538474054b8d4f7d06b58c058be78509a384740d955ed3fd76b58c04681994a9a384740e576d43dd76b58c019b380649538474060d9bbf5d06b58c02bf05f6a95384740
  bbox:
  - -97.6850128
  - 46.4420591
  - -97.6846289
  - 46.4422093
publishable: true
---

# 85002988 — Ransom County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Three stories under flat roof, 60x100ft, five bays; outer front bays smaller/set back, central entrance bay with boldly fluted pilasters, lined spandrels, patterned lintel, RANSOM COUNTY COURT HOUSE frieze; granite base, Bedford stone exterior over hollow tile. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `f51a9cad-b065-4a77-9f43-f150b261b96c` v3, score 114.5, dist 0.0m,
area 489.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint, name-sim 0.98 'Ransom County Court House', score 114.5; 29.4x16.5m vs nomination 100x60ft.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.68478246, 46.44211932), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.5m, total 12.2m. Eave 11.5m three stories; parapet total 12.2m; Overture height 6.6 rejected as partial.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Fluting columns beside the central pilasters with capitals/bases, frieze lettering field with letter ticks (text not modelled), patterned lintel blocks, set-back bay piers, lined spandrels, wider entrance steps. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
