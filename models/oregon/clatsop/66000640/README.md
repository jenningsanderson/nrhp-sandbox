---
nrhp_ref: '66000640'
nrhp_refs_all:
- '66000640'
name: Fort Clatsop National Memorial
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 4.5 mi. S of Astoria
gers_id: f8a2882e-40ca-4c0e-92e3-12fc6ffb18a7
status: held
publishable: false
held_reason: 'footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around parade;
  site ensemble not rooted'
lon: -123.8789972
lat: 46.1341637
eave_height_m: 3.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000640
quality:
  verdict: held
  held_reason: 'footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around
    parade; site ensemble not rooted'
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows
    around parade; site ensemble not rooted'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-fragment: 114m2 single diamond vs 50ft-square
    fort of two cabin rows around parade; site ensemble not rooted independentReview: spurious porch removed
    (log cabin row), log-course bands added; held confirmed (114m2 fragment vs 50ft-square fort ensemble)'
sculpt: sculpt.py
source_script: pipeline/manual/66000640.py
model_file: models/oregon/clatsop/models-by-gers/f8a2882e-40ca-4c0e-92e3-12fc6ffb18a7.gltf
index: models/oregon/clatsop/index.yaml
---

# 66000640 — Fort Clatsop National Memorial

4.5 mi. S of Astoria, Astoria, Clatsop County, Oregon.

Status **held** — held: footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around parade; site ensemble not rooted. GERS `f8a2882e-40ca-4c0e-92e3-12fc6ffb18a7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/66000640.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around parade; site ensemble not rooted

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around parade; site ensemble not rooted

## Judge / review summary

Review verdicts: Verdict: Held — footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around parade; site ensemble not rooted independentReview: spurious porch removed (log cabin row), log-course bands added; held confirmed (114m2 fragment vs 50ft-square fort ensemble)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**66000640 — Fort Clatsop National Memorial (Astoria)**

Verdict: Held — footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around parade; site ensemble not rooted

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Reconstructed log fort 50ft square, two cabin rows around 20x48ft parade, wood shakes, cedar-plank chimneys; footprint 114m2 diamond is one fragment, not fort ensemble

Model: bespoke `pipeline/manual/66000640.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 114 m2, GERS `f8a2882e-40ca-4c0e-92e3-12fc6ffb18a7`).
Eave 3.2 m, total/ridge 5.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
chimney_at(b,b.cx,b.cy,6.0,mat='wall',s=0.9). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/66000640.py`; packet `models/oregon/by-gers/f8a2882e-40ca-4c0e-92e3-12fc6ffb18a7/model.gltf` +
`metadata.json` (51470 bytes, sha256 b14efea2ba20…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: spurious porch removed (log cabin row), log-course bands added; held confirmed (114m2 fragment vs 50ft-square fort ensemble).

Render3: render3. Verdict: held. Held reason: footprint-fragment: 114m2 single diamond vs 50ft-square fort of two cabin rows around parade; site ensemble not rooted.
