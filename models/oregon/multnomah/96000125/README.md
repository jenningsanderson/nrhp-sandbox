---
nrhp_ref: '96000125'
nrhp_refs_all:
- '96000125'
name: Portland Van and Storage Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 407 NE. Broadway
gers_id: ebe40521-b412-42f9-93e2-059517b6976c
status: held
publishable: false
held_reason: Footprint 210m2 strip 6.8x31m vs 97x132ft building (1189m2); fragment only, needs rematch
lon: -122.6711467
lat: 45.5340151
eave_height_m: 17.5
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000125
quality:
  verdict: held
  held_reason: Footprint 210m2 strip 6.8x31m vs 97x132ft building (1189m2); fragment only, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Held — footprint mismatch: Footprint 210m2 strip 6.8x31m vs
    97x132ft building (1189m2); fragment only, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/96000125.py
model_file: models/oregon/multnomah/models-by-gers/ebe40521-b412-42f9-93e2-059517b6976c.gltf
index: models/oregon/multnomah/index.yaml
---

# 96000125 — Portland Van and Storage Building

407 NE. Broadway, Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 210m2 strip 6.8x31m vs 97x132ft building (1189m2); fragment only, needs rematch. GERS `ebe40521-b412-42f9-93e2-059517b6976c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000125.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Held — footprint mismatch: Footprint 210m2 strip 6.8x31m vs 97x132ft building (1189m2); fragment only, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000125 — Portland Van and Storage Building (Portland)**

Verdict: Held — footprint mismatch: Footprint 210m2 strip 6.8x31m vs 97x132ft building (1189m2); fragment only, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Portland Van and Storage 5-story south/2-story north reinforced concrete 97x132ft, red clinker brick street facades cast-stone pilasters, parapet patterned brick cast-stone ornaments coping, Tudor-arch street openings main entrance Broadway, stucco street level; photos south/east + north 2-story

Model: bespoke `pipeline/manual/96000125.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 210 m2, GERS `ebe40521-b412-42f9-93e2-059517b6976c`).
Eave 17.5 m, total 18.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: Footprint 210m2 strip 6.8x31m vs 97x132ft building (1189m2); fragment only, needs rematch. Model exists but must be excluded from manifest pending rematch.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
arch entry/parapet band too subtle; strengthened both. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/96000125.py`; packet `models/oregon/by-gers/ebe40521-b412-42f9-93e2-059517b6976c/model.gltf` +
`metadata.json` (271864 bytes, sha256 0149b7b1b1a9…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/96000125-Text.pdf), nomination photos viewed (96000125-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to Broadway/east street facades; Tudor-arch entry reduced; held confirmed (fragment strip vs 97x132ft building).
- Status after review: held — Footprint 210m2 strip 6.8x31m vs 97x132ft building (1189m2); fragment only, needs rematch.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
