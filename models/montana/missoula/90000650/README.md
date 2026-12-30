---
nrhp_ref: '90000650'
nrhp_refs_all:
- '90000650'
name: Labor Temple
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 208 E. Main St.
gers_id: 7fe9e72a-ebcb-4df1-970c-3d5316e13663
status: finished
publishable: true
held_reason: null
lon: -113.99226727586208
lat: 46.87081616206896
eave_height_m: 7.76
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000650.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000650.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000650
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000650.py
model_file: models/montana/missoula/models-by-gers/7fe9e72a-ebcb-4df1-970c-3d5316e13663.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99226727586208
  lat: 46.87081616206896
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000001d000000a4e430f3787f5cc0b32ec95c746f47402df9e989787f5cc005cbc7a4756f47403917354e797f5cc06a90381a766f47405730e01b797f5cc0b741edb7766f4740df9d21c1797f5cc0bdd0121a776f47402d527298797f5cc087d1bd98776f4740a3096f6a7b7f5cc08d463eaf786f474012fb5f097f7f5cc0d9f1bad97a6f47403b8bdea9807f5cc08535dfd27b6f4740b627edb2847f5cc06c01463c7e6f4740459a1d4e857f5cc0617369577c6f4740b50aac2d867f5cc06730a1dd7c6f4740d9afe023877f5cc025276e707d6f4740e4f8a1d2887f5cc0a2e6f5717e6f4740720976b28a7f5cc077d7d9907f6f474065cb4d2f8c7f5cc0e529abe97a6f4740c42c0f2d8d7f5cc0527644cf776f47406a9cf28d8d7f5cc0050d47a1766f474076ee87e98c7f5cc0ff7d213f766f4740d1425dff897f5cc0b35cdb80746f47403d2d9a29887f5cc08368ad68736f47409a000d80827f5cc05c994b05706f47402a0f1ce17e7f5cc0a4ada5db6d6f4740023a820a7d7f5cc04b3acac16c6f474037ac04e67c7f5cc0398721286d6f474074886eac7a7f5cc0d047742a746f47409e38ca0b7a7f5cc0f437fcc9736f4740b0027cb7797f5cc0833463d1746f4740a4e430f3787f5cc0b32ec95c746f4740
  bbox:
  - -113.9930148
  - 46.8705065
  - -113.9917321
  - 46.8710805
  index_anchor_offset_m: 8.41
---

# 90000650 — Labor Temple

208 E. Main St., Missoula, Missoula County, Montana.

Status **finished**. GERS `7fe9e72a-ebcb-4df1-970c-3d5316e13663`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000650.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, three-story brick commercial building with five front bays, projecting metal cornice, brick pilasters and terra cotta capitals between upstairs bays
- molded metal cornice features large modillions; front upstairs window openings have been infilled with glass blocks
- west side has a stepped parapet, low-fire stretcher bond brick, second- and third-floor double-hung windows with three-tiered header relief arches
- sign painted on the brick at the top of the building reads Labor Temple, faded Murphy Motors sign under it
- rear second floor header relief arched windows filled with brick; first floor centered recessed entry flanked by large paneled entry and recessed door with grated windows

## Gaps

- MAJOR FOOTPRINT MISMATCH: Overture polygon is a merged commercial block ~98x63m (28 vertices), not this building. Model is inferred 14m-wide x 30m-deep Labor Temple segment centered at NRHP-point projection on south (E. Main) edge; segment position/depth inference needs coordinator review before manifest merge.
- Three-story text vs front photo two levels: upper glass-block panels modeled spanning floors 2-3; west/rear two window rows modeled per text.
- Painted Labor Temple / Murphy Motors and Union Hall signs as blank panels/blade, no lettering geometry. East party-wall fenestration inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
