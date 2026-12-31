---
nrhp_ref: '77001016'
name: Billings County Courthouse
state: north-dakota
county: Billings
city: Medora
address: 4th St. and 4th Ave.
gers_id: 02b2bbe1-69f7-4e61-9e9a-90d8a91358b3
status: finished
held_reason: null
lon: -103.5227255154
lat: 46.9130543385
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001016
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4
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
  - 4
sculpt: sculpt.py
anchor:
  lon: -103.5227255154
  lat: 46.9130543385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e345706d72e159c00aa1832ee17447400dc51d6f72e159c08cef3092e2744740f97bce8275e159c0e5f27a8be2744740a67d737f75e159c0f969dc9bdf744740e14d6d5f76e159c0cfea2e9adf744740c3efa65b76e159c024c7e75fdc7447405fa0ff7975e159c04e469561dc7447400ba2a47675e159c0916fa58dd9744740a72a23e472e159c00eedad92d974474084c76dea72e159c0ed03da67df7447408998124974e159c09a057f64df744740b317c04a74e159c0b6a2282be1744740e345706d72e159c00aa1832ee1744740
  bbox:
  - -103.5228499
  - 46.9128892
  - -103.5226091
  - 46.9131644
publishable: true
---

# 77001016 — Billings County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Oldest part first floor of 2-story frame central portion, clapboard walls, brick chimney at ridge, wood-shingled roofs; 1-story brick wings north and south with hipped roofs, barred windows in south wing/jail; second story 1913, gabled roof hipped at front/rear, courtroom above, BILLINGS COUNTY COURT HOUSE sign in front gable. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `02b2bbe1-69f7-4e61-9e9a-90d8a91358b3` v2, score 57.5, dist 4.5m,
area 383.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassignment by name/form: 'Billings County Courthouse Museum' 383.7m2 score 57.5 chosen; larger 'Billings Country Courthouse' 1048.8m2 south is the later courthouse, rejected.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-103.5227255154, 46.9130543385), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 9.0m. Central eave 6.8m, gable total 9.0m; wings 3.6m eave.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Brick wings desaturated to muted brick; barred jail windows (vertical bars + rail) on the south wing, clapboard shadow courses on the central block, gable-sign lettering field, side and wing-end fenestration. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
