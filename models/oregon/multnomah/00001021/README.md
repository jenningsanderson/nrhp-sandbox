---
nrhp_ref: '00001021'
nrhp_refs_all:
- '00001021'
name: Meier & Frank Warehouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1438 NW Irving St.
gers_id: a34016e5-0f68-4a62-8356-523605897353
status: finished
publishable: true
held_reason: null
lon: -122.6860442
lat: 45.5273956
eave_height_m: 26.0
total_height_m: 26.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001021
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/00001021.py
model_file: models/oregon/multnomah/models-by-gers/a34016e5-0f68-4a62-8356-523605897353.gltf
index: models/oregon/multnomah/index.yaml
---

# 00001021 — Meier & Frank Warehouse

1438 NW Irving St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a34016e5-0f68-4a62-8356-523605897353`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001021.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00001021 — Meier & Frank Warehouse (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Meier&Frank Warehouse 7st concrete flat roof, industrial sash grid piers, loading dock; photo long concrete facade

Model: bespoke `pipeline/manual/00001021.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 1623 m2, GERS `a34016e5-0f68-4a62-8356-523605897353`).
Eave 26.0 m, total 26.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (band2(b,3.6,3.9,'trim',0.12); band2(b,14.4,14.7,'trim',0.12)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/00001021.py`; packet `models/oregon/by-gers/a34016e5-0f68-4a62-8356-523605897353/model.gltf` +
`metadata.json` (997555 bytes, sha256 a6d853cd6c2b…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: azimuth flipped to Irving St south facade, belt courses at base/seventh floor (Sec7), loading arch widened. Regenerated bespoke script; render3: render3. Verdict: Publishable.
