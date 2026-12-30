---
nrhp_ref: '80003345'
nrhp_refs_all:
- '80003345'
name: Porter-Brasfield House
state: oregon
county: Linn
county_slug: linn
city: Shedd
address: 31838 Fayetteville Dr.
gers_id: b000826a-9bb3-4904-84f1-d409d79bdf12
status: held
publishable: false
held_reason: Footprint 286m2 bbox24x18m vs T-plan wings 22x29ft+22x32ft (~111m2 plus woodshed); merges
  adjacent mass, needs rematch
lon: -123.1128202
lat: 44.46109
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003345
quality:
  verdict: held
  held_reason: Footprint 286m2 bbox24x18m vs T-plan wings 22x29ft+22x32ft (~111m2 plus woodshed); merges
    adjacent mass, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Held — footprint mismatch: Footprint 286m2 bbox24x18m vs T-plan
    wings 22x29ft+22x32ft (~111m2 plus woodshed); merges adjacent mass, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/80003345.py
model_file: models/oregon/linn/models-by-gers/b000826a-9bb3-4904-84f1-d409d79bdf12.gltf
index: models/oregon/linn/index.yaml
---

# 80003345 — Porter-Brasfield House

31838 Fayetteville Dr., Shedd, Linn County, Oregon.

Status **held** — held: Footprint 286m2 bbox24x18m vs T-plan wings 22x29ft+22x32ft (~111m2 plus woodshed); merges adjacent mass, needs rematch. GERS `b000826a-9bb3-4904-84f1-d409d79bdf12`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003345.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Held — footprint mismatch: Footprint 286m2 bbox24x18m vs T-plan wings 22x29ft+22x32ft (~111m2 plus woodshed); merges adjacent mass, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003345 — Porter-Brasfield House (Shedd)**

Verdict: Held — footprint mismatch: Footprint 286m2 bbox24x18m vs T-plan wings 22x29ft+22x32ft (~111m2 plus woodshed); merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5-story T-plan Gothic farmhouse 1874, weatherboard, gable roof, east front, full-width entry porch + 2-story recessed piazza center 3 bays, 4/4 sash, 1.5-story west woodshed; photo east elevation

Model: bespoke `pipeline/manual/80003345.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 286 m2, GERS `b000826a-9bb3-4904-84f1-d409d79bdf12`).
Eave 6.4 m, total 9.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: Footprint 286m2 bbox24x18m vs T-plan wings 22x29ft+22x32ft (~111m2 plus woodshed); merges adjacent mass, needs rematch. Model exists but must be excluded from manifest pending rematch.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
porch/piazza underscaled vs photo; enlarged porch and piazza band. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003345.py`; packet `models/oregon/by-gers/b000826a-9bb3-4904-84f1-d409d79bdf12/model.gltf` +
`metadata.json` (148090 bytes, sha256 d15f5745c696…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/80003345-Text.pdf), nomination photos viewed (80003345-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to east front; entry porch and 2-story piazza narrowed from full merged-footprint width to documented east volumes; held confirmed (T-plan vs merged footprint).
- Status after review: held — Footprint 286m2 bbox24x18m vs T-plan wings 22x29ft+22x32ft (~111m2 plus woodshed); merges adjacent mass, needs rematch.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
