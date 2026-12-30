---
nrhp_ref: '85003039'
nrhp_refs_all:
- '85003039'
name: Wimer, James, Octagonal Barn
state: oregon
county: Douglas
county_slug: douglas
city: Lookingglass
address: 1191 Coos Bay Wagon Rd.
gers_id: 794ecd5d-c0d0-47a1-8315-bcc054f0f54d
status: held
publishable: false
held_reason: Footprint 268m2 stepped ML polygon (20.1x19.3m, not octagonal) contradicts 31ft/side 74ft-overall
  octagonal barn (~423m2); merges lean-to/adjacent mass, needs rematch DEMOTED by reviewer
lon: -123.5060472
lat: 43.1782777
eave_height_m: 6.8
total_height_m: 18.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003039.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003039.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003039
quality:
  verdict: held
  held_reason: Footprint 268m2 stepped ML polygon (20.1x19.3m, not octagonal) contradicts 31ft/side 74ft-overall
    octagonal barn (~423m2); merges lean-to/adjacent mass, needs rematch DEMOTED by reviewer
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/85003039.py
model_file: models/oregon/douglas/models-by-gers/794ecd5d-c0d0-47a1-8315-bcc054f0f54d.gltf
index: models/oregon/douglas/index.yaml
---

# 85003039 — Wimer, James, Octagonal Barn

1191 Coos Bay Wagon Rd., Lookingglass, Douglas County, Oregon.

Status **held** — held: Footprint 268m2 stepped ML polygon (20.1x19.3m, not octagonal) contradicts 31ft/side 74ft-overall octagonal barn (~423m2); merges lean-to/adjacent mass, needs rematch DEMOTED by reviewer. GERS `794ecd5d-c0d0-47a1-8315-bcc054f0f54d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003039.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003039 — Wimer, James, Octagonal Barn (Lookingglass)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1892 octagonal barn 31ft/side 74ft overall, vertical board-batten, 45-degree corrugated metal roof nearly 60ft to octagonal cupola, paired main doors north/south, NE lean-to shiplap; photos elevations/lean-to

Model: bespoke `pipeline/manual/85003039.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 268 m2, GERS `794ecd5d-c0d0-47a1-8315-bcc054f0f54d`).
Eave 6.8 m, total 17.5 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
roof cone/cupola underscaled vs 60ft height; raised cone and cupola. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/85003039.py`; packet `models/oregon/by-gers/794ecd5d-c0d0-47a1-8315-bcc054f0f54d/model.gltf` +
`metadata.json` (68521 bytes, sha256 da85a7adc209…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/85003039-Text.pdf), nomination photos viewed (85003039-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: DEMOTED publishable->held: stepped ML footprint is not the documented octagon and area contradicts 74ft barn; south lean-to shed removed (lean-to is NE), cupola shrunk to photo scale, azimuth to south paired doors.
- Status after review: held — Footprint 268m2 stepped ML polygon (20.1x19.3m, not octagonal) contradicts 31ft/side 74ft-overall octagonal barn (~423m2); merges lean-to/adjacent mass, needs rematch DEMOTED by reviewer.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
