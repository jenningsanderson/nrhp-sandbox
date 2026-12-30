---
nrhp_ref: '80003329'
nrhp_refs_all:
- '80003329'
name: Rogue Elk Hotel
state: oregon
county: Jackson
county_slug: jackson
city: Trail
address: 27390 OR 62
gers_id: 1ac6a91c-917b-4a50-bb43-c9496b366e78
status: finished
publishable: true
held_reason: null
lon: -122.75814308000001
lat: 42.662024646666666
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003329
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: 2-level veranda widened to 4x26ft columns/photo, balcony
    slab and front gable rescaled, azimuth to veranda front'
sculpt: sculpt.py
source_script: pipeline/manual/80003329.py
model_file: models/oregon/jackson/models-by-gers/1ac6a91c-917b-4a50-bb43-c9496b366e78.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.75814308000001
  lat: 42.662024646666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000a45a9fcd85b05ec0752ed681bd544540270ba9ec85b05ec010abe408be544540c6f6ff1689b05ec0d5f48f74bc544540b446f3b688b05ec023c621d1ba54454050e67a3686b05ec01127e60fbc544540d92846f185b05ec0c4bde8e1ba54454005ce082582b05ec0640b9cc7bc5445406aaa82ac82b05ec0da63d817bf5445400a719b5f83b05ec03910edbebe5445408d21a57e83b05ec0d48cfb45bf544540f713df9a85b05ec03453b538be544540741eba4585b05ec07c4d6ac3bc5445409ee2827d85b05ec0b7dbe4a6bc5445400968c7b285b05ec0c327428fbd544540a45a9fcd85b05ec0752ed681bd544540
  bbox:
  - -122.7583673
  - 42.6619512
  - -122.7579434
  - 42.6620872
  index_anchor_offset_m: 8.12
---

# 80003329 — Rogue Elk Hotel

27390 OR 62, Trail, Jackson County, Oregon.

Status **finished**. GERS `1ac6a91c-917b-4a50-bb43-c9496b366e78`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003329.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: 2-level veranda widened to 4x26ft columns/photo, balcony slab and front gable rescaled, azimuth to veranda front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003329 — Rogue Elk Hotel (Trail)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2-story frame hotel flat main roof, front gable over 2-level verandas 4x26ft paneled columns, encircling veranda wide front stair, double glass doors; photo south front

Model: bespoke `pipeline/manual/80003329.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 267 m2, GERS `1ac6a91c-917b-4a50-bb43-c9496b366e78`).
Eave 6.8 m, total/ridge 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
bay(b,FRONT,t=0.5,w=7.0,depth=2.4,h0=3.6,h1=4.0,mat='trim'). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003329.py`; packet `models/oregon/by-gers/1ac6a91c-917b-4a50-bb43-c9496b366e78/model.gltf` +
`metadata.json` (163087 bytes, sha256 d65e9a8e96a3…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: 2-level veranda widened to 4x26ft columns/photo, balcony slab and front gable rescaled, azimuth to veranda front.

Render3: render3. Verdict: publishable.
