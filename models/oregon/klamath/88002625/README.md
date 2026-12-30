---
nrhp_ref: '88002625'
nrhp_refs_all:
- '88002625'
name: Comfort Station No. 72
state: oregon
county: Klamath
county_slug: klamath
city: Crater Lake
address: Rim Dr., in Rim Village Campground
gers_id: 6050f7a4-d947-46c2-9231-200d023c9643
status: held
publishable: false
held_reason: 'footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2)'
lon: -122.1468298
lat: 42.9110634
eave_height_m: 3.0
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002625
quality:
  verdict: held
  held_reason: 'footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2)'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft
    (~44m2)'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-merged-duplicate: 676m2/37x44m same GERS
    as 88002624 vs station 18x26.3ft (~44m2) independentReview: azimuth to front; held confirmed (same
    676m2 GERS as No.68 vs 18x26-4ft station; packet shared, last-written by this ref) | 88002624: azimuth
    to front; held confirmed (676m2 shared duplicate GERS vs 28x16ft station)'
sculpt: sculpt.py
source_script: pipeline/manual/88002625.py
model_file: models/oregon/klamath/models-by-gers/6050f7a4-d947-46c2-9231-200d023c9643.gltf
index: models/oregon/klamath/index.yaml
---

# 88002625 — Comfort Station No. 72

Rim Dr., in Rim Village Campground, Crater Lake, Klamath County, Oregon.

Status **held** — held: footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2). GERS `6050f7a4-d947-46c2-9231-200d023c9643`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88002625.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2)

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2)

## Judge / review summary

Review verdicts: Verdict: Held — footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2) independentReview: azimuth to front; held confirmed (same 676m2 GERS as No.68 vs 18x26-4ft station; packet shared, last-written by this ref) | 88002624: azimuth to front; held confirmed (676m2 shared duplicate GERS vs 28x16ft station)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88002625 — Comfort Station No. 72 (Crater Lake)**

Verdict: Held — footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Rustic stone/wood 1.5-story comfort station 18x26-4ft, steep shake gable, board-batten gable ends, ribbon windows; photo S with cafeteria behind; footprint same 676m2 GERS as No.68 merged lodge

Model: bespoke `pipeline/manual/88002625.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 676 m2, GERS `6050f7a4-d947-46c2-9231-200d023c9643`).
Eave 3.0 m, total/ridge 6.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
chimney_at(b,b.cx,b.cy,6.8,mat='stone',s=0.8). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/88002625.py`; packet `models/oregon/by-gers/6050f7a4-d947-46c2-9231-200d023c9643/model.gltf` +
`metadata.json` (121775 bytes, sha256 114217bd55af…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: azimuth to front; held confirmed (same 676m2 GERS as No.68 vs 18x26-4ft station; packet shared, last-written by this ref).

Render3: render3. Verdict: held. Held reason: footprint-merged-duplicate: 676m2/37x44m same GERS as 88002624 vs station 18x26.3ft (~44m2).
