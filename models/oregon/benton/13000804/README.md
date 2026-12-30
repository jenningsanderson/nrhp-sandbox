---
nrhp_ref: '13000804'
nrhp_refs_all:
- '13000804'
name: North Palestine Baptist Church
state: oregon
county: Benton
county_slug: benton
city: Adair Village
address: Near 7300 NE. Arnold Ave.
gers_id: 535c2ce0-90d4-417a-b3ee-f36179e791db
status: held
publishable: false
held_reason: 'footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination
  8.0m-wide east front x13.5m long'
lon: -123.2136972
lat: 44.6722521
eave_height_m: 4.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000804.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000804.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000804
quality:
  verdict: held
  held_reason: 'footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination
    8.0m-wide east front x13.5m long'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs
    nomination 8.0m-wide east front x13.5m long'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-orientation-wrong: 6.2x17.9m long axis N-S
    with 4.8m east/west ends vs nomination 8.0m-wide east front x13.5m long independentReview: entry narrowed,
    azimuth corrected; held confirmed (footprint long axis N-S vs 26-4x44-5ft east-front church, embedded
    photos)'
sculpt: sculpt.py
source_script: pipeline/manual/13000804.py
model_file: models/oregon/benton/models-by-gers/535c2ce0-90d4-417a-b3ee-f36179e791db.gltf
index: models/oregon/benton/index.yaml
---

# 13000804 — North Palestine Baptist Church

Near 7300 NE. Arnold Ave., Adair Village, Benton County, Oregon.

Status **held** — held: footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination 8.0m-wide east front x13.5m long. GERS `535c2ce0-90d4-417a-b3ee-f36179e791db`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000804.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination 8.0m-wide east front x13.5m long

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination 8.0m-wide east front x13.5m long

## Judge / review summary

Review verdicts: Verdict: Held — footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination 8.0m-wide east front x13.5m long independentReview: entry narrowed, azimuth corrected; held confirmed (footprint long axis N-S vs 26-4x44-5ft east-front church, embedded photos)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**13000804 — North Palestine Baptist Church (Adair Village)**

Verdict: Held — footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination 8.0m-wide east front x13.5m long

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting. Photos embedded in Text PDF; Photos PDF placeholder/not-digitized, labelled in metadata materials.

Evidence: 1-story Gothic Revival church 26-4x44-5ft front east, steep front gable wood shingles, shiplap, 4/4 windows shutters, central pedimented entrance, no tower; photos embedded in Text PDF, Photos PDF not digitized

Model: bespoke `pipeline/manual/13000804.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 84 m2, GERS `535c2ce0-90d4-417a-b3ee-f36179e791db`).
Eave 4.4 m, total/ridge 8.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=2.4,h0=4.2,h=8.4). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/13000804.py`; packet `models/oregon/by-gers/535c2ce0-90d4-417a-b3ee-f36179e791db/model.gltf` +
`metadata.json` (43859 bytes, sha256 bbaab74108b5…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: entry narrowed, azimuth corrected; held confirmed (footprint long axis N-S vs 26-4x44-5ft east-front church, embedded photos).

Render3: render3. Verdict: held. Held reason: footprint-orientation-wrong: 6.2x17.9m long axis N-S with 4.8m east/west ends vs nomination 8.0m-wide east front x13.5m long.
