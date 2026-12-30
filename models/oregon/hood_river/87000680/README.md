---
nrhp_ref: '87000680'
nrhp_refs_all:
- '87000680'
name: Mt. Hood School House
state: oregon
county: Hood River
county_slug: hood_river
city: Mt. Hood
address: OR 35
gers_id: 99e8e6b9-c283-4dda-8023-f5c2933301f2
status: finished
publishable: true
held_reason: null
lon: -121.56695236153845
lat: 45.53908703076923
eave_height_m: 4.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000680
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000680.py
model_file: models/oregon/hood_river/models-by-gers/99e8e6b9-c283-4dda-8023-f5c2933301f2.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.56695236153845
  lat: 45.53908703076923
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000005d797f724a645ec048cca266fec44640a456f3774a645ec085043175fcc44640bea7cd9346645ec0910e0f61fcc4464083eb408c46645ec030702f1fffc446404189851046645ec07231ab1cffc446403b5684f645645ec0f61e78c608c5464010131e7e48645ec04318e4d308c54640b10ae58e48645ec0523aa28c02c546405d797f724a645ec04c35b39602c54640daf687774a645ec094a531b500c54640c23ef0e74a645ec053e4b5b700c546409edb3aee4a645ec0070b2769fec446405d797f724a645ec048cca266fec44640
  bbox:
  - -121.5670734
  - 45.538952
  - -121.5667702
  - 45.5393319
  index_anchor_offset_m: 18.31
---

# 87000680 — Mt. Hood School House

OR 35, Mt. Hood, Hood River County, Oregon.

Status **finished**. GERS `99e8e6b9-c283-4dda-8023-f5c2933301f2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000680.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000680 — Mt. Hood School House, Mt. Hood**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st+basement frame school weatherboard,hip roof,W gable porch,square shingle belfry flared base hip cap,1925 gymnasium wing in T footprint,photo W+side
Model: eave 4.6 m, total 8.2 m; GERS 99e8e6b9-c283-4dda-8023-f5c2933301f2; Overture footprint area 688 m2, queue height 4.990344524383545, floors None, match score 63.0. Bespoke script pipeline/manual/87000680.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/87000680.py; models/oregon/by-gers/99e8e6b9-c283-4dda-8023-f5c2933301f2/model.gltf; models/oregon/by-gers/99e8e6b9-c283-4dda-8023-f5c2933301f2/metadata.json; render1; render2; 87000680-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: square shingle belfry with hip cap repositioned/enlarged over W porch slope and porch widened per W photo/Sec7; TOTAL corrected 8.2->11.0 for belfry. Regenerated bespoke script (no procedural generator), render3 saved: render3.
