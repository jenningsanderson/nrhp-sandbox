---
nrhp_ref: '92001782'
nrhp_refs_all:
- '92001782'
name: McCall, Tracy, House
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: 110 N. Montana Ave.
gers_id: 87e8aba7-ce5c-486a-9571-2fa5442d9c95
status: finished
publishable: true
held_reason: null
lon: -108.90967815714285
lat: 45.3930893
eave_height_m: 3.3
total_height_m: 8.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001782
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint plan fits house incl. west rear wing step; Overture height 2.77m inconsistent
    with 1.5-story gambrel, overridden.
  gaps_count: 4
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001782.py
model_file: models/montana/carbon/models-by-gers/87e8aba7-ce5c-486a-9571-2fa5442d9c95.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.90967815714285
  lat: 45.3930893
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000d1cdfe40393a5bc0725e526b50b246409cd4e132383a5bc07863416150b246405a136635383a5bc0139ed0eb4fb246406d286b8a363a5bc072a609db4fb2464049aeac7e363a5bc00c4bf21252b246406c92c437393a5bc03bfda02e52b24640d1cdfe40393a5bc0725e526b50b24640
  bbox:
  - -108.9097445
  - 45.393062
  - -108.9095761
  - 45.393133
  index_anchor_offset_m: 19.64
---

# 92001782 — McCall, Tracy, House

110 N. Montana Ave., Fromberg, Carbon County, Montana.

Status **finished**. GERS `87e8aba7-ce5c-486a-9571-2fa5442d9c95`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001782.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint plan fits house incl. west rear wing step; Overture height 2.77m inconsistent with 1.5-story gambrel, overridden.

## Gaps

- Contributing garage (Photos pp.7,9) excluded: matched house only
- Removed front porch/balcony not restored; deck remnant + balcony door shown
- Diamond-in-relief concrete lintels simplified to arched trim; partial eave returns omitted
- Rear enclosed porch/shed additions merged into one low west wing

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001782 Tracy McCall House — manual review**

Sources: nomination Text (read, S7/description) + Photos pp.1,3,5 (S/W, E/S, N/W) (viewed). Script `pipeline/manual/92001782.py`; renders render1, render2.

Render1: intersecting front-gambrel prism tangled over east face, oversized chimneys. Render2/3 (az70, east front): main flared gambrel with shingled east end, 3 gambrel openings, centred entry + cottage windows, two ridge chimneys, low west rear wing. Remaining: removed porch/balcony not restored, diamond lintels simplified, garage excluded.

Note: shared render() is a painter's-sort preview; occasional triangle interleaving (window trim, sign panels) is a preview artifact, glTF geometry is depth-tested in viewers. Gaps/footprintMismatch/heights recorded in model metadata.json.

### Independent review 2026-12-24 — verdict: fixed

Render3 (az70, east) vs Photos pp.1,3. Largest: main gambrel ridge ran E-W with east end as show front, contradicting 'flared side-gambrel' + photo p.1 south shingled gambrel end. Rebuilt main gambrel ridge N-S (shingled N/S ends, south windows) with intersecting east front gambrel (3 openings), chimneys on primary ridge near end walls, frieze band. Remaining: removed porch/balcony not restored, diamond lintels simplified, garage excluded. Total 8.62m glTF-verified; Overture 2.77m rejection verified.
