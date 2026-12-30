---
nrhp_ref: '79003736'
nrhp_refs_all:
- '79003736'
name: Columbia Gorge Hotel
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: W of Hood River at 9000 Westcliffe Dr.
gers_id: 824a34aa-462b-49a8-902d-3fedec9de7ed
status: finished
publishable: true
held_reason: null
lon: -121.55403929032258
lat: 45.711646548387094
eave_height_m: 11.5
total_height_m: 30.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003736.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003736.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003736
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
source_script: pipeline/manual/79003736.py
model_file: models/oregon/hood_river/models-by-gers/824a34aa-462b-49a8-902d-3fedec9de7ed.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.55403929032258
  lat: 45.711646548387094
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001f000000d9af3bdd79635ec0a14b38f416db4640bc96900f7a635ec09605137f14db464005c58f3177635ec03140a20914db46409351651877635ec04e25034015db4640d0d1aa9674635ec08a5759db14db46405aa148f773635ec0d7c0560916db4640b3d2a41474635ec007793d9814db46406c26df6c73635ec0245e9ece15db4640c5573b8a73635ec05516855d14db4640ef1ea0fb72635ec06090f46915db46406c4084b872635ec0ddb1d82615db464096ed43de72635ec0a9a44e4013db46407365506d70635ec0b55208e412db46404ab8904770635ec078ec67b114db4640d978b0c56e635ec0c689af7614db46409e60ff756e635ec0118b187618db46401b683ee76e635ec0b282df8618db46404ab8904770635ec082caf8f719db46409cdec5fb71635ec004a9143b1adb464060ac6f6072635ec01d05888219db46408368ad6873635ec02e7079ac19db46402a37514b73635ec02e3c2f151bdb46402d24607479635ec0c84274081cdb464015e2917879635ec015e0bbcd1bdb4640626534f279635ec01cd13deb1adb4640624b8fa67a635ec08d4468041bdb46408cf84ecc7a635ec0e7c3b30419db4640919be1067c635ec0c9aa083719db46405b40683d7c635ec02a1bd65416db464026ff93bf7b635ec0f4a5b73f17db4640d9af3bdd79635ec0a14b38f416db4640
  bbox:
  - -121.554458
  - 45.711514
  - -121.553617
  - 45.711793
  index_anchor_offset_m: 2.12
---

# 79003736 — Columbia Gorge Hotel

W of Hood River at 9000 Westcliffe Dr., Hood River, Hood River County, Oregon.

Status **finished**. GERS `824a34aa-462b-49a8-902d-3fedec9de7ed`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003736.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79003736 — Columbia Gorge Hotel, Hood River**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 3-4st stucco Italian Villa/Mission hotel,low hipped tile roofs,arched openings,S veranda between ells,square observation tower 100ft with arcades+octagonal mirador,photo SE
Model: eave 11.5 m, total 30.5 m; GERS 824a34aa-462b-49a8-902d-3fedec9de7ed; Overture footprint area 1259 m2, queue height 10.170881271362305, floors None, match score 55.0. Bespoke script pipeline/manual/79003736.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/79003736.py; models/oregon/by-gers/824a34aa-462b-49a8-902d-3fedec9de7ed/model.gltf; models/oregon/by-gers/824a34aa-462b-49a8-902d-3fedec9de7ed/metadata.json; render1; render2; 79003736-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: observation tower arcades + octagonal mirador added to reach 100ft tower (TOTAL 30.5 kept) per SE photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
