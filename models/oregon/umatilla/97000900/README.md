---
nrhp_ref: '97000900'
nrhp_refs_all:
- '97000900'
name: Echo Methodist Church
state: oregon
county: Umatilla
county_slug: umatilla
city: Echo
address: 1 Bonanza St.
gers_id: 93f0c0d1-034e-496c-ae5b-fe57e7993182
status: held
publishable: false
held_reason: 'footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2)'
lon: -119.194659
lat: 45.7429417
eave_height_m: 6.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000900
quality:
  verdict: held
  held_reason: 'footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2)'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2)'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft
    (~214m2) independentReview: arched window narrowed, crenelated tower total corrected, azimuth to front;
    held confirmed (66m2 fragment vs 46x50ft church)'
sculpt: sculpt.py
source_script: pipeline/manual/97000900.py
model_file: models/oregon/umatilla/models-by-gers/93f0c0d1-034e-496c-ae5b-fe57e7993182.gltf
index: models/oregon/umatilla/index.yaml
---

# 97000900 — Echo Methodist Church

1 Bonanza St., Echo, Umatilla County, Oregon.

Status **held** — held: footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2). GERS `93f0c0d1-034e-496c-ae5b-fe57e7993182`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000900.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2)

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2)

## Judge / review summary

Review verdicts: Verdict: Held — footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2) independentReview: arched window narrowed, crenelated tower total corrected, azimuth to front; held confirmed (66m2 fragment vs 46x50ft church)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000900 — Echo Methodist Church (Echo)**

Verdict: Held — footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2-story T-plan Gothic church 46x50ft, weatherboard stone foundation, moderately pitched gable wood shakes, crenelated corner tower 10x10ft (steeple removed), large arched N/W windows, hip east addition; footprint 66m2 fragment

Model: bespoke `pipeline/manual/97000900.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 66 m2, GERS `93f0c0d1-034e-496c-ae5b-fe57e7993182`).
Eave 6.4 m, total/ridge 10.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
arch_front(b,FRONT,t=0.5,w=2.6,h0=1.8,h1=5.8). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/97000900.py`; packet `models/oregon/by-gers/93f0c0d1-034e-496c-ae5b-fe57e7993182/model.gltf` +
`metadata.json` (107923 bytes, sha256 1a7d695b1b70…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: arched window narrowed, crenelated tower total corrected, azimuth to front; held confirmed (66m2 fragment vs 46x50ft church).

Render3: render3. Verdict: held. Held reason: footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2).
