---
nrhp_ref: '99000780'
nrhp_refs_all:
- '99000780'
name: Aegerter, David and Maggie, Barn
state: oregon
county: Linn
county_slug: linn
city: Scio
address: 41915 Ridge Dr.
gers_id: 2e89e973-81de-4dbb-be31-9817b0e5d026
status: held
publishable: false
held_reason: 'footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2)'
lon: -122.7437838
lat: 44.7482
eave_height_m: 4.0
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000780.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000780.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000780
quality:
  verdict: held
  held_reason: 'footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2)'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2)'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft
    (~170m2) independentReview: hay hood added, gambrel end retained, azimuth to north end; held confirmed
    (73m2 fragment vs 38x48ft barn)'
sculpt: sculpt.py
source_script: pipeline/manual/99000780.py
model_file: models/oregon/linn/models-by-gers/2e89e973-81de-4dbb-be31-9817b0e5d026.gltf
index: models/oregon/linn/index.yaml
---

# 99000780 — Aegerter, David and Maggie, Barn

41915 Ridge Dr., Scio, Linn County, Oregon.

Status **held** — held: footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2). GERS `2e89e973-81de-4dbb-be31-9817b0e5d026`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000780.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2)

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2)

## Judge / review summary

Review verdicts: Verdict: Held — footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2) independentReview: hay hood added, gambrel end retained, azimuth to north end; held confirmed (73m2 fragment vs 38x48ft barn)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000780 — Aegerter, David and Maggie, Barn (Scio)**

Verdict: Held — footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1915 gambrel-roof barn 38x48ft end-opening, drop siding, metal roof (orig wood shingle), hay hood north, circular gable ornaments in photo, 5 west/4 east windows; footprint 73m2 fragment

Model: bespoke `pipeline/manual/99000780.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 73 m2, GERS `2e89e973-81de-4dbb-be31-9817b0e5d026`).
Eave 4.0 m, total/ridge 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=2.2,h0=4.6,h=8.9). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/99000780.py`; packet `models/oregon/by-gers/2e89e973-81de-4dbb-be31-9817b0e5d026/model.gltf` +
`metadata.json` (62292 bytes, sha256 67476c968a38…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: hay hood added, gambrel end retained, azimuth to north end; held confirmed (73m2 fragment vs 38x48ft barn).

Render3: render3. Verdict: held. Held reason: footprint-fragment: 73m2/7.2x10.7m vs barn 38x48ft (~170m2).
