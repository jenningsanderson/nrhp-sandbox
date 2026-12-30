---
nrhp_ref: '81000346'
nrhp_refs_all:
- '81000346'
name: Rea School
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: W of Bozeman
gers_id: d9619cbd-7a66-454b-9ff0-b47ddf9f0391
status: finished
publishable: true
held_reason: null
lon: -111.124804
lat: 45.6720208
eave_height_m: 3.7
total_height_m: 6.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000346
quality:
  verdict: legacy-review-publishable
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict publishable recorded in judge_summary; no rubric scores and no JUDGE.md, so sculpting package verdict is UNJUDGED. Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint length exceeds square-plan text; porch zone accounts for south strip,
    labelled.
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable (assumptive match flagged).'
sculpt: sculpt.py
source_script: pipeline/manual/81000346.py
model_file: models/montana/gallatin/models-by-gers/d9619cbd-7a66-454b-9ff0-b47ddf9f0391.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.124804
  lat: 45.6720208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/gallatin-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000f5b9da8afdc75bc0f2e9b12d03d64640a96a82a8fbc75bc0f2e9b12d03d64640a96a82a8fbc75bc03eeb1a2d07d64640f5b9da8afdc75bc03eeb1a2d07d64640f5b9da8afdc75bc0f2e9b12d03d64640
  bbox:
  - -111.12485
  - 45.671972
  - -111.124735
  - 45.672094
  index_anchor_offset_m: 1.62
---

# 81000346 — Rea School

W of Bozeman, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `d9619cbd-7a66-454b-9ff0-b47ddf9f0391`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000346.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one story detached square plan frame, hip roof, clapboard siding
- five large windows north wall; west three small square windows + secondary/basement doors
- central door flanked by four symmetrical windows; raised L porch south+west
- gable dormer two small windows N+S; 1962 addition east wall; concrete foundation
- photo p.1: south front, steep hip, covered dormer, tall brick chimney, low east addition

## Footprint mismatch

Footprint length exceeds square-plan text; porch zone accounts for south strip, labelled.

## Gaps

- 1962 east addition visible in photo is outside footprint and omitted
- Footprint 8.9x13.5 m longer N-S than text square plan; main hip set north, porch fills south/west
- Dormer windows covered in photo, modelled pale

## Judge / review summary

Review verdicts: Verdict: publishable (assumptive match flagged).

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000346 — Rea School, W of Bozeman**

Verdict: publishable (assumptive match flagged).
Match: d9619cbd-7a66-454b-9ff0-b47ddf9f0391 verified latest Overture
2026-12-16.0, 121.4 m2, lidar h5.3, 11.4 m from NRHP point. fa506337 rejected
(5170 Gooch Hill Rd point inside, house h3.8); 156acee7 = 5130 Gooch Hill.
Evidence: nomination text read, Photos p.1 viewed (south front).
Iterations: render1 long flat hip, wrong azimuth -> render2 square-plan hip,
SW view, dormer fixed, porch lowered -> judge render3 confirmed.
Judge scores: 4/4/4/4/3. Footprint 8.9x13.5 m vs square-plan text labelled;
1962 east addition outside footprint omitted. Script pipeline/manual/81000346.py.

Independent judge 2026-12-28 (agent 5321ac91-61c8-4fac-8664-dc46443df197, did not sculpt; re-read nomination text + viewed cached photos vs render): scores 3.5/3.5/3.5/4/3. Largest: L-porch slab tips floating ~0.9 m beyond footprint east/north, posts invisible -> slabs flush, stouter posts, lower apron, re-render3. Remaining: dormer single dark window vs text two small covered windows, 1962 east addition omitted (outside footprint), footprint longer than square-plan text. Footprint 3.0 >=2.5, not held. Index bytes/sha256/triangles/reviewer/judgeScores updated. No site/other counties/push.
