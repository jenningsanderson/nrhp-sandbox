---
nrhp_ref: '92001378'
nrhp_refs_all:
- '92001378'
name: Crumpacker, Maurice, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 12714 SW. Iron Mountain Blvd.
gers_id: 2f202189-555e-47ba-9015-e5e96b243c65
status: finished
publishable: true
held_reason: null
lon: -122.6583728
lat: 45.4330176
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001378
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
source_script: pipeline/manual/92001378.py
model_file: models/oregon/multnomah/models-by-gers/2f202189-555e-47ba-9015-e5e96b243c65.gltf
index: models/oregon/multnomah/index.yaml
---

# 92001378 — Crumpacker, Maurice, House

12714 SW. Iron Mountain Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2f202189-555e-47ba-9015-e5e96b243c65`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001378.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001378 — Crumpacker, Maurice, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Tudor Revival stucco 2st long rectangle+L garage wing, steep gables bays projections, roughcast plaster chimneys, wood shake roof casements; photo white gabled front

Model: bespoke `pipeline/manual/92001378.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 353 m2, GERS `2f202189-555e-47ba-9015-e5e96b243c65`).
Eave 6.0 m, total 10.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx-6,b.cy,10.8,s=1.0); chimney_at(b,b.cx+6,b.cy,10.8,s=1.0); bay(b,FRONT,t=0.85,w=2.8,depth=0.9,h0=0.3,h1=5.4)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/92001378.py`; packet `models/oregon/by-gers/2f202189-555e-47ba-9015-e5e96b243c65/model.gltf` +
`metadata.json` (304370 bytes, sha256 77b86e6c1482…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: steep gables + arched entry moved from north edge to west front edges10/14 (photo west elevation), bay glass split, azimuth to west front. Regenerated bespoke script; render3: render3. Verdict: Publishable.
