---
nrhp_ref: '80002417'
nrhp_refs_all:
- '80002417'
name: Gallatin Gateway Inn
state: montana
county: Gallatin
county_slug: gallatin
city: Gallatin Gateway
address: U.S. 191
gers_id: a8d9f5b5-51c3-4c00-b6a9-b09748cfbfcb
status: finished
publishable: true
held_reason: null
lon: -111.198875448
lat: 45.593671244
eave_height_m: 8.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002417
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon 47x84m, width 30-40m, vs text linear structure approx 250x40ft
    (76x12.2m); terrace/west areas apparently merged into polygon. Model is evidence form (12.5m main
    bar along east edge + east terrace/colonnade + west wings at notches + diagonal SW kitchen wing);
    much of polygon west side left empty rather than fabricating a 30m-wide bar.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002417.py
model_file: models/montana/gallatin/models-by-gers/a8d9f5b5-51c3-4c00-b6a9-b09748cfbfcb.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.198875448
  lat: 45.593671244
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000019000000d3aef83cb5cc5bc01a96f551fccb46402c9b3924b5cc5bc0747ade8d05cc4640db6cacc4bccc5bc0f125f9b605cc4640702c83c5bccc5bc0b60d486705cc46405e79da2bbdcc5bc09265773705cc4640bddd3763bdcc5bc009826cfe04cc4640b1ea6289bdcc5bc0d46eaaa404cc464040a54a94bdcc5bc00497225404cc4640a5c97b8bbdcc5bc0510658f503cc46403a162532bdcc5bc0c393275a03cc464011244ad6bccc5bc00427913303cc4640f9e17bdabccc5bc0f34b0ee901cc4640fbdc1a22b8cc5bc0c4995fcd01cc46406c393c29b8cc5bc0ad495c6cffcb46408fd838acbacc5bc08f029f7affcb4640f41373b5bacc5bc00e8c1766fccb46406cac6983b8cc5bc055528259fccb464066be839fb8cc5bc0b34b0ae2f2cb4640175d8363bbcc5bc0bf83faf1f2cb46409f93de37becc5bc008fab083efcb46408829368bbccc5bc06393a1cfeccb4640a1b9f369bacc5bc0f189d063efcb4640c174b570b4cc5bc06ed9c644efcb464056067a4db4cc5bc09d18ed4cfccb4640d3aef83cb5cc5bc01a96f551fccb4640
  bbox:
  - -111.19911
  - 45.5931644
  - -111.1985048
  - 45.5939244
  index_anchor_offset_m: 26.99
---

# 80002417 — Gallatin Gateway Inn

U.S. 191, Gallatin Gateway, Gallatin County, Montana.

Status **finished**. GERS `a8d9f5b5-51c3-4c00-b6a9-b09748cfbfcb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002417.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- linear (north/south) structure aproximately 250' long by approximately 40' wide with a kitchen/residential wing angling off the main structure to the southwest
- exterior of the building consists of a moderately textured buff stucco. The roof is of red clay tiles
- east elevation (entrance area) is landscaped around a raised terrace which runs almost the length of the building
- main entrance is covered by a large canopy the materials of which are patterned copper and decorative glass panels
- entrance hall consists of a high vaulted room approximately 60' x 40' ... height is approximately 35'
- east wall of the ballroom consists of a series of arched French doors which open to an exterior colonade of doric order

## Footprint mismatch

MAJOR: Overture polygon 47x84m, width 30-40m, vs text linear structure approx 250x40ft (76x12.2m); terrace/west areas apparently merged into polygon. Model is evidence form (12.5m main bar along east edge + east terrace/colonnade + west wings at notches + diagonal SW kitchen wing); much of polygon west side left empty rather than fabricating a 30m-wide bar.

## Gaps

- West wings at north/middle footprint notches are interpretation; nomination describes only main bar + SW kitchen wing, employee structures/pump house not modeled (separate structures, not in matched footprint clearly).
- Bay count along 75m east facade estimated from distant photo p.1 + room sizes in text; not countable in photo.
- Sign lettering omitted by design (blank sign band); canopy patterned copper/glass simplified to accent slab.
- Interior vaulted entrance hall/ballroom heights expressed only in central bay massing.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
