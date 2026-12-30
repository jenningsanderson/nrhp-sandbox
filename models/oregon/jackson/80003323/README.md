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
lon: -122.8737282
lat: 42.3285861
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
