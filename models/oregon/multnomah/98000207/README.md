---
nrhp_ref: '98000207'
nrhp_refs_all:
- '98000207'
name: Northwestern Electric Company--Alberta Substation
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2701-2717 NE Alberta St.
gers_id: 64ef8786-36fe-483a-b928-aeffee991728
status: finished
publishable: true
held_reason: null
lon: -122.6375275
lat: 45.55920979230769
eave_height_m: 6.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000207.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000207.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000207
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: pilasters added to 3-bay south front, Roman-arch entry
    narrowed, truncated hip tile roof retained, azimuth to south front'
sculpt: sculpt.py
source_script: pipeline/manual/98000207.py
model_file: models/oregon/multnomah/models-by-gers/64ef8786-36fe-483a-b928-aeffee991728.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6375275
  lat: 45.55920979230769
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000ea807fa5cea85ec0ef61e58695c746409c9e1caacea85ec08b321b6492c74640315ef3aacea85ec003c5d9be91c74640c7293a92cba85ec09e899fb591c7464009ebb58fcba85ec02639605793c746408c9bbfaecba85ec0bbf8365893c7464098bca6accba85ec090a1630795c74640b55cecaccca85ec0e39fbe0a95c746407fbc57adcca85ec055b7c4db94c74640438765d8cda85ec0a8b51fdf94c74640aec78ed7cda85ec03123618495c7464067463f1acea85ec0c5e2378595c74640ea807fa5cea85ec0ef61e58695c74640
  bbox:
  - -122.637614
  - 45.5591342
  - -122.6374244
  - 45.5592507
  index_anchor_offset_m: 0.49
---

# 98000207 — Northwestern Electric Company--Alberta Substation

2701-2717 NE Alberta St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `64ef8786-36fe-483a-b928-aeffee991728`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000207.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: pilasters added to 3-bay south front, Roman-arch entry narrowed, truncated hip tile roof retained, azimuth to south front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000207 — Northwestern Electric Company--Alberta Substation (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1-story Mediterranean Revival substation 41ft square concrete stucco, low truncated hip Mission tile, entablature corner pilasters string course, 3-bay south front Roman-arch entries tall arched windows; photo south

Model: bespoke `pipeline/manual/98000207.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 165 m2, GERS `64ef8786-36fe-483a-b928-aeffee991728`).
Eave 6.2 m, total/ridge 7.9 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arch_front(b,FRONT,t=0.5,w=2.4,h0=0.2,h1=4.4). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/98000207.py`; packet `models/oregon/by-gers/64ef8786-36fe-483a-b928-aeffee991728/model.gltf` +
`metadata.json` (90956 bytes, sha256 388f4e84e239…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: pilasters added to 3-bay south front, Roman-arch entry narrowed, truncated hip tile roof retained, azimuth to south front.

Render3: render3. Verdict: publishable.
