---
nrhp_ref: '78002290'
nrhp_refs_all:
- '78002290'
name: Taverner, George, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 912 Siskiyou Blvd.
gers_id: d83b33a3-b4db-4730-bf9d-01ffd9bb5cf6
status: finished
publishable: true
held_reason: null
lon: -122.70036374444446
lat: 42.189381488888884
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002290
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
source_script: pipeline/manual/78002290.py
model_file: models/oregon/jackson/models-by-gers/d83b33a3-b4db-4730-bf9d-01ffd9bb5cf6.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.70036374444446
  lat: 42.189381488888884
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000095d2d803d2ac5ec04c84b2953c18454005b93077d2ac5ec0edd79dee3c184540fa0d130dd2ac5ec03a419b1c3e184540dcacb0cfd2ac5ec04b36c3b23e1845404d96a47cd2ac5ec0aa807b9e3f184540e7cafb93d3ac5ec0a994e876401845406f078fdbd4ac5ec052e5c5d33c184540824d428ed2ac5ec035481c0d3b18454095d2d803d2ac5ec04c84b2953c184540
  bbox:
  - -122.7004918
  - 42.1893021
  - -122.7003183
  - 42.1894673
  index_anchor_offset_m: 3.43
---

# 78002290 — Taverner, George, House

912 Siskiyou Blvd., Ashland, Jackson County, Oregon.

Status **finished**. GERS `d83b33a3-b4db-4730-bf9d-01ffd9bb5cf6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002290.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002290 — Taverner, George, House (Ashland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1904 two-story house 36x40ft, round NW turret conical roof, clapboard ground/shingle upper, complex hip+gambrel roof, ashlar foundation, NW entry porch ashlar columns+deck, oriel, sleeping porch south; photos NW turret

Model: bespoke `pipeline/manual/78002290.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 146 m2, GERS `d83b33a3-b4db-4730-bf9d-01ffd9bb5cf6`).
Eave 6.4 m, total 10.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
turret cone too small; enlarged turret and porch deck. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/78002290.py`; packet `models/oregon/by-gers/d83b33a3-b4db-4730-bf9d-01ffd9bb5cf6/model.gltf` +
`metadata.json` (108177 bytes, sha256 d50f2fec9263…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/78002290-Text.pdf), nomination photos viewed (78002290-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to NW turret/porch corner; entry porch deck narrowed with ashlar-column scale, protruding bay reduced to west oriel window.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
