---
nrhp_ref: '80003343'
nrhp_refs_all:
- '80003343'
name: Howe, C. J., Building
state: oregon
county: Linn
county_slug: linn
city: Brownsville
address: 104 Spaulding Ave.
gers_id: 934e1271-f9c5-48f8-9135-11e71446013f
status: finished
publishable: true
held_reason: null
lon: -122.98423094
lat: 44.39407198
eave_height_m: 7.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003343
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003343.py
model_file: models/oregon/linn/models-by-gers/934e1271-f9c5-48f8-9135-11e71446013f.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.98423094
  lat: 44.39407198
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f6ea88e8fcbe5ec0fac6212c743246405a7cafc6febe5ec000cc10227432464072be7dc2febe5ec0994ddb1a6c324640eab298d8fcbe5ec03a45a22b6c324640f6ea88e8fcbe5ec0fac6212c74324640
  bbox:
  - -122.9843003
  - 44.3939241
  - -122.9841825
  - 44.3941703
  index_anchor_offset_m: 2.84
---

# 80003343 — Howe, C. J., Building

104 Spaulding Ave., Brownsville, Linn County, Oregon.

Status **finished**. GERS `934e1271-f9c5-48f8-9135-11e71446013f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003343.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Patterned brick parapet schematic crest/band
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003343 — Howe, C. J., Building (Brownsville)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/80003343-Text.pdf`, `80003343-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: brick commercial 2st 90x30ft 26ft high stone foundation, tar roof concealed freestanding parapet 4ft, west wall brick pilasters long panel, segmental arches 2nd windows decorative brick coursing checkerboard/sawtooth/diamond parapet, large plate glass north opaque transom, iron cylindrical posts main entry; photos historic Spaulding Ave commercial row

Model: bespoke `pipeline/manual/80003343.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 250 m2, GERS `934e1271-f9c5-48f8-9135-11e71446013f`).
Eave 7.9 m, total 8.6 m, roof `flat`, floors/opening rows 2,
front azimuth ~0deg. Features written in script: band, crest.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Patterned brick parapet schematic crest/band. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/80003343.py`; packet `models/oregon/by-gers/934e1271-f9c5-48f8-9135-11e71446013f/model.gltf` +
`metadata.json` (226297 bytes, sha256 2c2036bda4fe…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003343-Text.pdf`), nomination photos viewed (`80003343-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: free-standing parapet is 4ft high concealing tar roof (Sec7), cresting not evidenced; parapet raised, cresting removed, checkerboard transition band added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
