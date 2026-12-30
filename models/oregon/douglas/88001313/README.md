---
nrhp_ref: '88001313'
nrhp_refs_all:
- '88001313'
name: Smith, Bernard Pitzer, House
state: oregon
county: Douglas
county_slug: douglas
city: Myrtle Creek
address: 15892 Old Hwy. 99, S
gers_id: 6fd00b1a-9ffa-436f-9ff9-ed6cd6bf4780
status: held
publishable: false
held_reason: Footprint 356m2 bbox31x26m vs main+rear wing ~106m2; merges farm-complex buildings, needs
  rematch
lon: -123.3552955
lat: 43.0618566
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001313
quality:
  verdict: held
  held_reason: Footprint 356m2 bbox31x26m vs main+rear wing ~106m2; merges farm-complex buildings, needs
    rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Held — footprint mismatch: Footprint 356m2 bbox31x26m vs main+rear
    wing ~106m2; merges farm-complex buildings, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/88001313.py
model_file: models/oregon/douglas/models-by-gers/6fd00b1a-9ffa-436f-9ff9-ed6cd6bf4780.gltf
index: models/oregon/douglas/index.yaml
---

# 88001313 — Smith, Bernard Pitzer, House

15892 Old Hwy. 99, S, Myrtle Creek, Douglas County, Oregon.

Status **held** — held: Footprint 356m2 bbox31x26m vs main+rear wing ~106m2; merges farm-complex buildings, needs rematch. GERS `6fd00b1a-9ffa-436f-9ff9-ed6cd6bf4780`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001313.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Held — footprint mismatch: Footprint 356m2 bbox31x26m vs main+rear wing ~106m2; merges farm-complex buildings, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001313 — Smith, Bernard Pitzer, House (Myrtle Creek)**

Verdict: Held — footprint mismatch: Footprint 356m2 bbox31x26m vs main+rear wing ~106m2; merges farm-complex buildings, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: c.1875 Greek/Gothic Revival L-plan, 2-story main 41x18.5ft +1.5-story rear wing, weatherboard, cedar-shake gable, symmetrical facade pedimented window heads, central portico with 2nd-floor balcony, exterior gable chimneys; photo south facade

Model: bespoke `pipeline/manual/88001313.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 356 m2, GERS `6fd00b1a-9ffa-436f-9ff9-ed6cd6bf4780`).
Eave 6.2 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: Footprint 356m2 bbox31x26m vs main+rear wing ~106m2; merges farm-complex buildings, needs rematch. Model exists but must be excluded from manifest pending rematch.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
portico/balcony underscaled; enlarged portico and balcony band. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/88001313.py`; packet `models/oregon/by-gers/6fd00b1a-9ffa-436f-9ff9-ed6cd6bf4780/model.gltf` +
`metadata.json` (201095 bytes, sha256 192ad0b44862…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/88001313-Text.pdf), nomination photos viewed (88001313-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to south facade/portico (render2 showed rear); central portico+balcony narrowed to documented scale; held confirmed (farm-complex merged footprint).
- Status after review: held — Footprint 356m2 bbox31x26m vs main+rear wing ~106m2; merges farm-complex buildings, needs rematch.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
