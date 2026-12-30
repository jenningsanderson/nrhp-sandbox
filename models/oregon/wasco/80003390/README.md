---
nrhp_ref: '80003390'
nrhp_refs_all:
- '80003390'
name: Thompson, John L., House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 209 W. 3rd St.
gers_id: b25be67d-4480-46e2-bb43-eb16ef26c707
status: finished
publishable: true
held_reason: null
lon: -121.18628993749999
lat: 45.6026732375
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003390.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003390.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003390
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003390.py
model_file: models/oregon/wasco/models-by-gers/b25be67d-4480-46e2-bb43-eb16ef26c707.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.18628993749999
  lat: 45.6026732375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000800000047109d54ea4b5ec0403ad09e26cd464052595e03ec4b5ec0ceee7f3628cd4640dfc5562bee4b5ec08868cfc023cd4640ec76ac08ed4b5ec0d6f1a9ad22cd4640aab5300bed4b5ec0f4dc425722cd464057ba7141ec4b5ec0306bbd3a22cd4640281fcc37ec4b5ec0d0ecbab722cd464047109d54ea4b5ec0403ad09e26cd4640
  bbox:
  - -121.1864117
  - 45.6026071
  - -121.1861774
  - 45.6027897
  index_anchor_offset_m: 2.68
---

# 80003390 — Thompson, John L., House

209 W. 3rd St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `b25be67d-4480-46e2-bb43-eb16ef26c707`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003390.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003390 — Thompson, John L., House, The Dalles**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Thompson House 1889 1st L +1897 2.5st Queen Anne front wing 32x60ft,drop siding,cross-gable parlor pavilion,square corner tower pyramidal finial angled,1st porch pedimented gablet turned posts spindle frieze,imbricated shingles,basalt foundation,S front photo
Model: eave 6.6 m, total 9.8 m, 2 modelled floor(s), gable roof; GERS b25be67d-4480-46e2-bb43-eb16ef26c707; Overture footprint area 178 m2, queue height 5.771096229553223, floors None, match score 85.9. Bespoke features in script: tower_corner(b,FRONT,1,3.8,8.8,3.0); porch_front(b,FRONT,0.45,1.9,3.1,4); chimneys(b,2,TOTAL-0.8)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/80003390.py; models/oregon/by-gers/b25be67d-4480-46e2-bb43-eb16ef26c707/model.gltf; models/oregon/by-gers/b25be67d-4480-46e2-bb43-eb16ef26c707/metadata.json; render1; render2; 80003390-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: tower cap steeper, porch widened toward S front photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
