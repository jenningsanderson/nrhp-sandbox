---
nrhp_ref: '92000662'
nrhp_refs_all:
- '92000662'
name: US Coast Guard Station--Umpqua River, Administration and Equipment Buildings
state: oregon
county: Douglas
county_slug: douglas
city: Winchester Bay
address: Douglas Co. Rd. 87
gers_id: fb454b96-371c-4e32-8171-b2764101a6f6
status: finished
publishable: true
held_reason: null
lon: -124.1980188
lat: 43.6637939
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000662
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: front dormer raised into roof slope (was buried), portico
    retained, azimuth to front; equipment building separate south, not in footprint (caveat retained)'
sculpt: sculpt.py
source_script: pipeline/manual/92000662.py
model_file: models/oregon/douglas/models-by-gers/fb454b96-371c-4e32-8171-b2764101a6f6.gltf
index: models/oregon/douglas/index.yaml
---

# 92000662 — US Coast Guard Station--Umpqua River, Administration and Equipment Buildings

Douglas Co. Rd. 87, Winchester Bay, Douglas County, Oregon.

Status **finished**. GERS `fb454b96-371c-4e32-8171-b2764101a6f6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000662.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: front dormer raised into roof slope (was buried), portico retained, azimuth to front; equipment building separate south, not in footprint (caveat retained)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000662 — US Coast Guard Station--Umpqua River, Administration and Equipment Buildings (Winchester Bay)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival Administration/Crew Quarters 2.5-story +1-story wings, shingled, gable roofs red wood shingles dormers arched multi-pane, shutters, front portico balcony; equipment building separate south (not in this footprint, caveat)

Model: bespoke `pipeline/manual/92000662.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 240 m2, GERS `fb454b96-371c-4e32-8171-b2764101a6f6`).
Eave 6.8 m, total/ridge 10.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
dormer(b,b.cx-3,b.cy+3,7.4,w=1.3,d=1.2,h=1.1,yaw=3.14159); dormer(b,b.cx+3,b.cy+3,7.4,w=1.3,d=1.2,h=1.1,yaw=3.14159); chimney_at(b,b.cx-5,b.cy,11.0). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/92000662.py`; packet `models/oregon/by-gers/fb454b96-371c-4e32-8171-b2764101a6f6/model.gltf` +
`metadata.json` (245555 bytes, sha256 9035791e5376…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: front dormer raised into roof slope (was buried), portico retained, azimuth to front; equipment building separate south, not in footprint (caveat retained).

Render3: render3. Verdict: publishable.
