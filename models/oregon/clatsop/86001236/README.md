---
nrhp_ref: '86001236'
nrhp_refs_all:
- '86001236'
name: Bartlett, Robert Rensselaer, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1215 Fifteenth St.
gers_id: 0c8702e3-cd15-48c6-8a53-9831307c0271
status: finished
publishable: true
held_reason: null
lon: -123.8268022
lat: 46.1829048
eave_height_m: 4.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001236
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
source_script: pipeline/manual/86001236.py
model_file: models/oregon/clatsop/models-by-gers/0c8702e3-cd15-48c6-8a53-9831307c0271.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.8268022
  lat: 46.1829048
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000046240a2debf45ec01953550d67174740350708e6e8f45ec08ac67f26671747405fb4c70be9f45ec069ddabfb6c174740588ffb56ebf45ec0f86981e26c17474046240a2debf45ec01953550d67174740
  bbox:
  - -123.826864
  - 46.1828324
  - -123.826715
  - 46.1830134
  index_anchor_offset_m: 2.23
---

# 86001236 — Bartlett, Robert Rensselaer, House

1215 Fifteenth St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `0c8702e3-cd15-48c6-8a53-9831307c0271`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001236.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86001236 — Bartlett, Robert Rensselaer, House (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Bartlett Bungalow/Colonial Revival 1.5-story balloon frame, jerkin-head gables narrow lap siding, east shed dormer, imposing gabled porch pavilion coupled fluted Doric columns entablature broken pediment, symmetrical east front large 12/1 windows; photos east front/portico

Model: bespoke `pipeline/manual/86001236.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 213 m2, GERS `0c8702e3-cd15-48c6-8a53-9831307c0271`).
Eave 4.0 m, total 7.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
porch pavilion underscaled; enlarged porch and gablet. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/86001236.py`; packet `models/oregon/by-gers/0c8702e3-cd15-48c6-8a53-9831307c0271/model.gltf` +
`metadata.json` (113866 bytes, sha256 ddd23f43d40e…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/86001236-Text.pdf), nomination photos viewed (86001236-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: full-width porch slab replaced by narrow tall gabled Doric porch pavilion, long east shed dormer replaces ridge dormers/gablet, two brick chimneys added.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
