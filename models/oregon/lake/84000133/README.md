---
nrhp_ref: '84000133'
nrhp_refs_all:
- '84000133'
name: Bailey and Massingill Store
state: oregon
county: Lake
county_slug: lake
city: Lakeview
address: 4 N. E St.
gers_id: df937006-4d14-4716-b78f-198c93fefc40
status: finished
publishable: true
held_reason: null
lon: -120.3445606
lat: 42.18966062
eave_height_m: 5.55
total_height_m: 8.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000133
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: publishable. | Verdict: publishable, held=false preserved
    (no demotion). independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84000133.py
model_file: models/oregon/lake/models-by-gers/df937006-4d14-4716-b78f-198c93fefc40.gltf
index: models/oregon/lake/index.yaml
anchor:
  lon: -120.3445606
  lat: 42.18966062
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000efb490db0a165ec058d9887148184540d42cd0ee10165ec07620466348184540210f33ea10165ec0b3a6c3544418454006f75ed70a165ec02a1fdd6344184540efb490db0a165ec058d9887148184540
  bbox:
  - -120.3447835
  - 42.1895853
  - -120.3444117
  - 42.1897108
  index_anchor_offset_m: 3.35
---

# 84000133 — Bailey and Massingill Store

4 N. E St., Lakeview, Lake County, Oregon.

Status **finished**. GERS `df937006-4d14-4716-b78f-198c93fefc40`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000133.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- North wall material not stated - embossed metal continued, labelled; sign lettering not modelled (no photo textures); crest/finials restored in form though missing at nomination

## Judge / review summary

Review verdicts: Verdict: publishable. | Verdict: publishable, held=false preserved (no demotion). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84000133 Bailey and Massingill Store, Lakeview — manual review**

Sources: nomination Text+Photos cache read/viewed. Footprint 30.6x13.7m vs text 96x44ft, front west — publishable.
Model: embossed-metal frame body, east 22.5ft brick section arched windows, tall west false-front+sign band+title crest+finials, transom row, canopy, display windows, diagonal central entrance, cornice, sloping flat roof+covered skylight, south freight door, panel seams.
Render1: back viewpoint, brick top-fan artifact, display window overran corner. Fix: AZ232 SW view, roof quad split at brick section, windows shrunk, brick exterior faces only.
Render2 vs photo: false-front/storefront/long metal wall match. Gaps: north material unstated (metal continued, labelled), lettering not modelled, crest/finials restored though missing at nomination.
Verdict: publishable.

### Independent review (iteration 3)
Reviewer did not sculpt original. Re-read cached nomination Text, viewed cached Photos (first 3 photo pages), render2, script and metadata.
Largest discrepancy: Separate raised brick roof slab created floating slab/gap and covered skylight was an oversized pyramid; text: one tarred flat roof sloping to rear, covered central skylight.
Fix: Replaced with single sloping roof quad over frame+brick sections, lowered skylight to low covered curb, thickened canopy, added display-window mullions. Reran script with render3 and viewed render3.
Render3: false-front/sign band/transoms/canopy/display windows/long metal wall read; roof triangle is 2D painter artifact (quad geometry complete). Remaining: north material unstated, lettering not modelled, crest/finials restored though missing at nomination.
Verdict: publishable, held=false preserved (no demotion).
