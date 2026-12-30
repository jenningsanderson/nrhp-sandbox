---
nrhp_ref: '79002073'
nrhp_refs_all:
- '79002073'
name: U.S. Post Office and Courthouse
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 310 W. 6th St.
gers_id: 9024fde2-50df-4049-a1dd-cf7f1b136ed4
status: finished
publishable: true
held_reason: null
lon: -122.87719514
lat: 42.32554226
eave_height_m: 13.2
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002073
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: entry arch narrowed, string courses retained, azimuth
    to 7-bay front'
sculpt: sculpt.py
source_script: pipeline/manual/79002073.py
model_file: models/oregon/jackson/models-by-gers/9024fde2-50df-4049-a1dd-cf7f1b136ed4.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87719514
  lat: 42.32554226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000945ba49a23b85ec0e1293f04b0294540a413aeec27b85ec03135536bab2945404188bf8124b85ec04776a565a429454031d0b52f20b85ec0f76a91fea8294540945ba49a23b85ec0e1293f04b0294540
  bbox:
  - -122.8774368
  - 42.3253295
  - -122.8769645
  - 42.3256841
  index_anchor_offset_m: 3.95
---

# 79002073 — U.S. Post Office and Courthouse

310 W. 6th St., Medford, Jackson County, Oregon.

Status **finished**. GERS `9024fde2-50df-4049-a1dd-cf7f1b136ed4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002073.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: entry arch narrowed, string courses retained, azimuth to 7-bay front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002073 — U.S. Post Office and Courthouse (Medford)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 3-story brick US Post Office/Courthouse, granite/string courses, pilasters 7 bays, arched 10/10 first-story, French windows 2nd, 8/8 3rd, denticulated cornice stone parapet flat roof; photo NE

Model: bespoke `pipeline/manual/79002073.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 785 m2, GERS `9024fde2-50df-4049-a1dd-cf7f1b136ed4`).
Eave 13.2 m, total/ridge 14.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arch_front(b,FRONT,t=0.5,w=4.5,h0=0.2,h1=4.6). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/79002073.py`; packet `models/oregon/by-gers/9024fde2-50df-4049-a1dd-cf7f1b136ed4/model.gltf` +
`metadata.json` (485554 bytes, sha256 233042258094…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: entry arch narrowed, string courses retained, azimuth to 7-bay front.

Render3: render3. Verdict: publishable.
