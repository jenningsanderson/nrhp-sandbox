---
nrhp_ref: '80003323'
nrhp_refs_all:
- '80003323'
name: BPOE Lodge No. 1168
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 202 N. Central Ave.
gers_id: 1ba7e4bd-492a-4fe4-885f-def8f00343ba
status: finished
publishable: true
held_reason: null
lon: -122.87374389354838
lat: 42.32847711935484
eave_height_m: 13.2
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003323
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003323.py
model_file: models/oregon/jackson/models-by-gers/1ba7e4bd-492a-4fe4-885f-def8f00343ba.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87374389354838
  lat: 42.32847711935484
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000001f000000f5ec03dae7b75ec08a7cf20b0a2a4540428de7d8e6b75ec000378b170b2a454007d15ad1e6b75ec03cf3171f0b2a4540315008d3e6b75ec0fa319c210b2a45403a179007ecb75ec05a716028162a45406334e14dedb75ec0e35aa3d4142a45404c265de9ebb75ec0a4d3a9e1112a4540938a6b21edb75ec0a435069d102a45408d124fd1ecb75ec09f4abcf20f2a454062a4726eeeb75ec0f3203d450e2a4540c1f1c693eeb75ec034b4a61e0e2a4540ebe63d29eeb75ec06424d63d0d2a4540212812a7eeb75ec0b265f9ba0c2a454033993b44edb75ec0311d84ca092a45406fcb91dfecb75ec0dda85f330a2a454075b977c3ecb75ec0f5ea2d2f0a2a45405128b0a5ecb75ec04e9253e0092a4540b71ecf78ecb75ec0013dc38a092a45401610ff55ecb75ec0cc571355092a4540f2672e26ecb75ec007b87b14092a454046387705ecb75ec0c6c8edf2082a45409303d1eeebb75ec07ed470db082a45406a11f692ebb75ec049efc0a5082a45404c400235ebb75ec0ba34d99a082a4540f30ea617ebb75ec00d33349e082a4540112851e5eab75ec0b42feaa4082a4540beb6c887eab75ec0d8d7bad4082a45404de77926eab75ec084358419092a45400064d7ace9b75ec0d1b82693092a4540c41d1439e9b75ec0a2f20a9f082a4540f5ec03dae7b75ec08a7cf20b0a2a4540
  bbox:
  - -122.8739412
  - 42.3283876
  - -122.873463
  - 42.3288012
  index_anchor_offset_m: 12.12
---

# 80003323 — BPOE Lodge No. 1168

202 N. Central Ave., Medford, Jackson County, Oregon.

Status **finished**. GERS `1ba7e4bd-492a-4fe4-885f-def8f00343ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003323.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003323 — BPOE Lodge No. 1168 (Medford)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Beaux-Arts Classicism Elks lodge 3st square plan 85ft street frontages, grey pressed brick over concrete ground story, bowed corner entrance bay/portico colossal Corinthian columns, double piazzas, attic parapet + entablature, wreath clock; photo corner bow + piazzas

Model: bespoke `pipeline/manual/80003323.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 918 m2, GERS `1ba7e4bd-492a-4fe4-885f-def8f00343ba`).
Eave 13.2 m, total 14.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
bowed SW corner bay was missing/flat in render1; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003323.py`; packet `models/oregon/by-gers/1ba7e4bd-492a-4fe4-885f-def8f00343ba/model.gltf` +
`metadata.json` (376090 bytes, sha256 06c240be293d…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/80003323-Text.pdf), nomination photos viewed (conflation/oregon/cache/80003323-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: bowed corner turret spire removed (bow bay, not tower), portico columns raised to entablature, entry arch heightened, parapet clock added; footprint includes documented 1920s additions. Regenerated bespoke script (no procedural generator), render3 saved: render3.
