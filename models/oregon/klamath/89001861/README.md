---
nrhp_ref: '89001861'
nrhp_refs_all:
- '89001861'
name: Klamath Falls City Hall
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 226 S. 5th St.
gers_id: 1487ee28-85d8-45d5-ab5c-1492d38a9771
status: finished
publishable: true
held_reason: null
lon: -121.78208620000001
lat: 42.222972
eave_height_m: 9.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001861.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001861.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001861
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
source_script: pipeline/manual/89001861.py
model_file: models/oregon/klamath/models-by-gers/1487ee28-85d8-45d5-ab5c-1492d38a9771.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.78208620000001
  lat: 42.222972
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a6b73f170d725ec0d998d711871c4540a7052ffa0a725ec083a279008b1c4540feb4519d0e725ec05182fe428f1c4540fd6662ba10725ec0a7785c548b1c4540a6b73f170d725ec0d998d711871c4540
  bbox:
  - -121.782271
  - 42.222872
  - -121.78192
  - 42.223122
  index_anchor_offset_m: 2.87
---

# 89001861 — Klamath Falls City Hall

226 S. 5th St., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `1487ee28-85d8-45d5-ab5c-1492d38a9771`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001861.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001861 — Klamath Falls City Hall (Klamath Falls)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Klamath Falls City Hall Beaux Arts 2-story+daylight basement buff pressed brick 54x74ft rectangular flat roof, 4 bays pilastered columns, recessed entry pair fluted Ionic columns, balcony above entry, brick parapet dentil cornice medallion frieze, cupola removed c.1950 (not modelled); photos east/south/west

Model: bespoke `pipeline/manual/89001861.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 398 m2, GERS `1487ee28-85d8-45d5-ab5c-1492d38a9771`).
Eave 9.0 m, total 10.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
Ionic portico underscaled; enlarged porch columns/balcony. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89001861.py`; packet `models/oregon/by-gers/1487ee28-85d8-45d5-ab5c-1492d38a9771/model.gltf` +
`metadata.json` (137302 bytes, sha256 cbeb213fe7a1…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/89001861-Text.pdf), nomination photos viewed (89001861-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to SE/east facade; wide porch slab replaced by recessed entry with pair of tall Ionic columns, balcony band above entry retained, cupola correctly absent.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
