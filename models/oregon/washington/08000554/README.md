---
nrhp_ref: 08000554
nrhp_refs_all:
- 08000554
name: Doriot--Rider Log House
state: oregon
county: Washington
county_slug: washington
city: Tigard
address: 14850 132nd Terr, SW
gers_id: 1b5b08a8-9425-40d4-ba23-216e6d846de3
status: held
publishable: false
held_reason: Footprint 363m2 24x15m rectangle vs 28x26ft log house (68m2); merges adjacent mass, needs
  rematch
lon: -122.8114086
lat: 45.4132549
eave_height_m: 4.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000554.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000554.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000554
quality:
  verdict: held
  held_reason: Footprint 363m2 24x15m rectangle vs 28x26ft log house (68m2); merges adjacent mass, needs
    rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Held — footprint mismatch: Footprint 363m2 24x15m rectangle
    vs 28x26ft log house (68m2); merges adjacent mass, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/08000554.py
model_file: models/oregon/washington/models-by-gers/1b5b08a8-9425-40d4-ba23-216e6d846de3.gltf
index: models/oregon/washington/index.yaml
---

# 08000554 — Doriot--Rider Log House

14850 132nd Terr, SW, Tigard, Washington County, Oregon.

Status **held** — held: Footprint 363m2 24x15m rectangle vs 28x26ft log house (68m2); merges adjacent mass, needs rematch. GERS `1b5b08a8-9425-40d4-ba23-216e6d846de3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000554.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Held — footprint mismatch: Footprint 363m2 24x15m rectangle vs 28x26ft log house (68m2); merges adjacent mass, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08000554 — Doriot--Rider Log House (Tigard)**

Verdict: Held — footprint mismatch: Footprint 363m2 24x15m rectangle vs 28x26ft log house (68m2); merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1920s Doriot-Rider log house 1.5-story+basement 28x26ft saddle-notch logs mud/horsehair chinking, steep gable asphalt, brick chimney east gable, large multi-light windows north; photos in trees front/gable

Model: bespoke `pipeline/manual/08000554.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 363 m2, GERS `1b5b08a8-9425-40d4-ba23-216e6d846de3`).
Eave 4.2 m, total 7.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: Footprint 363m2 24x15m rectangle vs 28x26ft log house (68m2); merges adjacent mass, needs rematch. Model exists but must be excluded from manifest pending rematch.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
chimney/window bank underscaled; enlarged both. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/08000554.py`; packet `models/oregon/by-gers/1b5b08a8-9425-40d4-ba23-216e6d846de3/model.gltf` +
`metadata.json` (119139 bytes, sha256 013910044fbb…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/08000554-Text.pdf), nomination photos viewed (08000554-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to north elevation; undocumented bay removed, brick chimney moved to east gable end, basement band added; held confirmed.
- Status after review: held — Footprint 363m2 24x15m rectangle vs 28x26ft log house (68m2); merges adjacent mass, needs rematch.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
