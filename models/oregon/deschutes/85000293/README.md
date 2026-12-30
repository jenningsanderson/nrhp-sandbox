---
nrhp_ref: '85000293'
nrhp_refs_all:
- '85000293'
name: Old US Post Office
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 745 NW Wall
gers_id: 4f40d980-507b-471c-8790-a4c1584268f8
status: finished
publishable: true
held_reason: null
lon: -121.3156999
lat: 44.057999422222224
eave_height_m: 11.4
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000293
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85000293.py
model_file: models/oregon/deschutes/models-by-gers/4f40d980-507b-471c-8790-a4c1584268f8.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.3156999
  lat: 44.057999422222224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000007522c15433545ec049f1965066074640944a78422f545ec03f4459ae6d074640228326d332545ec055bc36c0710746405c397b6734545ec0c769e3e36e074640a327c00b36545ec0557ab7c3700746402ba96e8937545ec0da9255116e0746406166440e36545ec0da6a7b606c074640b4a61e0e37545ec0589297906a0746407522c15433545ec049f1965066074640
  bbox:
  - -121.3158897
  - 44.0578099
  - -121.3153845
  - 44.0581589
  index_anchor_offset_m: 5.69
---

# 85000293 — Old US Post Office

745 NW Wall, Bend, Deschutes County, Oregon.

Status **finished**. GERS `4f40d980-507b-471c-8790-a4c1584268f8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000293.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000293 — Old US Post Office (Bend)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Old Post Office 3st reinforced concrete light-beige brick veneer, flat roof 39ft, classical east facade, rectangular plan; construction photo flat parapet

Model: bespoke `pipeline/manual/85000293.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 837 m2, GERS `4f40d980-507b-471c-8790-a4c1584268f8`).
Eave 11.4 m, total 12.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (band2(b,3.8,4.15,'trim',0.14); band2(b,7.6,7.95,'trim',0.14)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/85000293.py`; packet `models/oregon/by-gers/4f40d980-507b-471c-8790-a4c1584268f8/model.gltf` +
`metadata.json` (550302 bytes, sha256 187b59932b96…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: entry arch narrowed, granite base band to first level (Sec7), azimuth to east facade. Regenerated bespoke script; render3: render3. Verdict: Publishable.
