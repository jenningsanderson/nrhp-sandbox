---
nrhp_ref: '80003310'
nrhp_refs_all:
- '80003310'
name: Hughes, Patrick, House
state: oregon
county: Curry
county_slug: curry
city: Sixes
address: Cape Blanco State Park
gers_id: 1422dcea-9d8c-4d7a-aba8-dad011d854d6
status: finished
publishable: true
held_reason: null
lon: -124.5387942
lat: 42.8423627
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003310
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
source_script: pipeline/manual/80003310.py
model_file: models/oregon/curry/models-by-gers/1422dcea-9d8c-4d7a-aba8-dad011d854d6.gltf
index: models/oregon/curry/index.yaml
---

# 80003310 — Hughes, Patrick, House

Cape Blanco State Park, Sixes, Curry County, Oregon.

Status **finished**. GERS `1422dcea-9d8c-4d7a-aba8-dad011d854d6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003310.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003310 — Hughes, Patrick, House (Sixes)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Patrick Hughes 2-story ranch house 46x68ft cross-axial wings Queen Anne/Eastlake, cedar shingle fancy butts variegated, shingled gable roof bracketed eaves/frieze, lunettes gable ends, shed porch SW angle + NE porch, SE hip sun porch + polygonal bay, paint ochre body/maroon trim/red roof; photos SE/NE

Model: bespoke `pipeline/manual/80003310.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 225 m2, GERS `1422dcea-9d8c-4d7a-aba8-dad011d854d6`).
Eave 6.2 m, total 9.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
porch/bay underscaled; enlarged both, roof to documented red. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003310.py`; packet `models/oregon/by-gers/1422dcea-9d8c-4d7a-aba8-dad011d854d6/model.gltf` +
`metadata.json` (127052 bytes, sha256 bdba29a9f88a…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/80003310-Text.pdf), nomination photos viewed (80003310-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to SE polygonal-bay front (render2 showed rear); three stuccoed ridge chimneys added per Sec7 (was one), porch scaled to SE sun-porch/bay.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
