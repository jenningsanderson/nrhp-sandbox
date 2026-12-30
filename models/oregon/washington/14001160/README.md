---
nrhp_ref: '14001160'
nrhp_refs_all:
- '14001160'
name: McDonald, Malcolm, House
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 22180 NW. Birch St.
gers_id: b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff
status: finished
publishable: true
held_reason: null
lon: -122.90461763181817
lat: 45.527419384090905
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001160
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
source_script: pipeline/manual/14001160.py
model_file: models/oregon/washington/models-by-gers/b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.90461763181817
  lat: 45.527419384090905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000002c0000009192c3cce3b95ec0b9228cfa7fc346401a31b3cfe3b95ec0ee1ba90881c34640f1df17f2e3b95ec0ee1ba90881c34640859feef2e3b95ec0acb6515381c34640fda4daa7e3b95ec0d635ff5481c34640fda4daa7e3b95ec0353e384481c3464074379902e3b95ec0883c934781c34640f701486de2b95ec0477b174a81c34640aa1fe571e2b95ec06a1db00683c34640bb140d08e3b95ec0abde2b0483c34640e5620cace3b95ec058e0d00083c3464050a335abe3b95ec0ff8062bf82c34640aff089d0e3b95ec06ac18bbe82c346407a50f5d0e3b95ec03a6b01eb82c346406253420be4b95ec0a5ab2aea82c346407fb1080fe4b95ec09368137184c34640cc90cfd0e4b95ec03f6ab86d84c346402cb011d2e4b95ec0a42f29e384c3464038ff0af4e4b95ec00f7052e284c34640f63d8ff6e4b95ec09839b8cf85c34640bac61d25e5b95ec0037ae1ce85c3464085268925e5b95ec08658fd1186c346408ab2124ee6b95ec0741b1e0c86c34640c052a74de6b95ec0f13c02c985c346408af72d84e6b95ec05c7d2bc885c3464096181582e6b95ec0d4b3c5da84c34640310bed9ce6b95ec03ff4eed984c346409c4b169ce6b95ec0da2e7e6484c34640546b065de7b95ec08730236184c34640360d4059e7b95ec099733ada82c346406c09f9a0e7b95ec070f48cd882c34640180b9e9de7b95ec00b1baf8a81c346400d8e9257e7b95ec0359a5c8c81c3464019af7955e7b95ec0be3be8c880c346405ab51089e7b95ec0297c11c880c346405ab51089e7b95ec0c440d7be80c34640f5a7e8a3e7b95ec0c440d7be80c34640cb283ba2e7b95ec00c21e7fd7fc3464066d6f786e7b95ec0a1e0bdfe7fc3464012d89c83e7b95ec0e3d583937ec346406e5d20f7e3b95ec0198d21a57ec346406e5d20f7e3b95ec024c511b57ec34640c15b7bfae3b95ec02463b5f97fc346409192c3cce3b95ec0b9228cfa7fc34640
  bbox:
  - -122.9047632
  - 45.5273003
  - -122.904445
  - 45.527529
  index_anchor_offset_m: 1.55
---

# 14001160 — McDonald, Malcolm, House

22180 NW. Birch St., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14001160.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14001160 — McDonald, Malcolm, House, Hillsboro**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 1911-12 Craftsman 1.5st+full basement huge,wood shingle+brick Flemish accents,steep hip roof deep eaves curved brackets/purlins,broad entry porch,multiple brick chimneys,porte-cochere brick piers,embedded photos red shingle walls
Model: eave 5.8 m, total 9.0 m, 2 modelled floor(s), hip roof; GERS b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff; Overture footprint area 414 m2, queue height 7.4, floors None, match score 95.0. Bespoke features in script: porch_front(b,FRONT,0.5,2.4,3.2,3); chimneys(b,3,TOTAL); dormers_front(b,FRONT,2,EAVE,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/14001160.py; models/oregon/by-gers/b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff/model.gltf; models/oregon/by-gers/b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff/metadata.json; render1; render2; 14001160-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: porte-cochere-scale porch, taller brick chimneys per embedded photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
