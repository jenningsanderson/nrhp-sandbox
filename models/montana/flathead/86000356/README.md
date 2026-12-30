---
nrhp_ref: '86000356'
nrhp_refs_all:
- '86000356'
name: Lower Nyack Snowshoe Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: W side of Nyack Creek Trail
gers_id: 2a8b9c72-bdfa-4b04-96bf-4473cbe6284a
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: null
lat: null
eave_height_m: 2.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000356
quality:
  verdict: held-unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Held status with held_reason recorded; no judge verdict or rubric scores recorded, sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but
    held from manifest/map pending rematch (see gaps/independentReview).'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000356.py
model_file: models/montana/flathead/models-by-gers/2a8b9c72-bdfa-4b04-96bf-4473cbe6284a.gltf
index: models/montana/flathead/index.yaml
---

# 86000356 — Lower Nyack Snowshoe Cabin

W side of Nyack Creek Trail, West Glacier, Flathead County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `2a8b9c72-bdfa-4b04-96bf-4473cbe6284a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000356.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000356 Lower Nyack Snowshoe Cabin — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/86000356.py`, footprint-rooted via `_batch2_builder.py`. No generic generator.

View compared: Front gable porch vs Photo 1.

### Iteration 1 -> 2
Render1/2 porch roof planes were painter-sorted invisible at az35 (verified present at az90/270); added underside layer+fascia and final render az285 showing log walls/stripes, queen-post porch, tie beam, corrugated roof extension.

Renders: render1, render2 (painter-sort artifacts on some openings are render-only; glTF is double-sided).

### Remaining gaps / flags
SEVERE footprint mismatch 245m2 vs ~39m2 nomination - flagged for match review; cabin at nomination size rooted to centroid/orientation. Woodpile/bars not modeled.

### Independent review 2026-12-24 — HELD
Independent review read Text+addendum cache, viewed Photo 1 + interior figures + render2. Geometry fixed in render3 (az55 front porch): planar gable, panel openings, woodpile. VERDICT HELD on match: footprint 19.8x13.4m/245m2 vs nomination ~8.5x4.6m/39m2 AND NRHP point ~5m east of footprint edge (13.8m from centroid) - polygon w83326258 is not this cabin as drawn. Cabin at nomination size centered on polygon centroid is placeholder rooting only; east porch orientation unverified. Do not pass as footprint-rooted pending match/footprint review.
Render: render3 viewed and iterated (azimuth/painter-sort checks; glTF double-sided).
