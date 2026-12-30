---
nrhp_ref: '10000849'
nrhp_refs_all:
- '10000849'
name: Central School
state: oregon
county: Umatilla
county_slug: umatilla
city: Milton-Freewater
address: 306 SW 2nd Ave
gers_id: 56c4661d-2406-4f69-8706-4d45758950f7
status: held
publishable: false
held_reason: Footprint is 159m-long merged modern campus (1951-84 gym/classroom buildings) vs rectangular
  1909-10 school; rooted model cannot represent historic school alone
lon: -118.3909621
lat: 45.933403
eave_height_m: 9
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000849.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000849.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000849
quality:
  verdict: held
  held_reason: Footprint is 159m-long merged modern campus (1951-84 gym/classroom buildings) vs rectangular
    1909-10 school; rooted model cannot represent historic school alone
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint is 159m-long merged modern campus (1951-84 gym/classroom buildings) vs
    rectangular 1909-10 school; rooted model cannot represent historic school alone
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — excluded from publishable set (sculptor review; independent
    review is a separate later pass, not claimed here). | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/10000849.py
model_file: models/oregon/umatilla/models-by-gers/56c4661d-2406-4f69-8706-4d45758950f7.gltf
index: models/oregon/umatilla/index.yaml
---

# 10000849 — Central School

306 SW 2nd Ave, Milton-Freewater, Umatilla County, Oregon.

Status **held** — held: Footprint is 159m-long merged modern campus (1951-84 gym/classroom buildings) vs rectangular 1909-10 school; rooted model cannot represent historic school alone. GERS `56c4661d-2406-4f69-8706-4d45758950f7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000849.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint is 159m-long merged modern campus (1951-84 gym/classroom buildings) vs rectangular 1909-10 school; rooted model cannot represent historic school alone

## Gaps

- Separate Photos PDF not digitized; embedded Text photos viewed
- Unseen elevations inferred plain from footprint; secondary bay rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: HELD — excluded from publishable set (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**10000849 — Central School (Milton-Freewater, OR)**

Verdict: HELD — excluded from publishable set (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1909-10 Central School 2st brick daylight basement hip roof, red/black woven brick concrete quoins, projecting pedimented E entry arch Tuscan columns, classical cornice; photos embedded in Text viewed. HELD footprint

Model: Overture footprint/GERS `56c4661d-2406-4f69-8706-4d45758950f7` roots shape/orientation/size; eave 9 m, total 12.5 m; model bbox approx 159.3 x 51.3 m plan, 12.5 m high. Packet `models/oregon/by-gers/56c4661d-2406-4f69-8706-4d45758950f7/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Held reason: Footprint is 159m-long merged modern campus (1951-84 gym/classroom buildings) vs rectangular 1909-10 school; rooted model cannot represent historic school alone

Gaps: Separate Photos PDF not digitized; embedded Text photos viewed; Unseen elevations inferred plain from footprint; secondary bay rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/10000849.py`, render1, render2, `models/oregon/by-gers/56c4661d-2406-4f69-8706-4d45758950f7/model.gltf`, `models/oregon/by-gers/56c4661d-2406-4f69-8706-4d45758950f7/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and embedded nomination photos in Text PDF viewed; render2 compared side-by-side with photo.
Held reason: Footprint is 159m-long merged modern campus (1951-84 gym/classroom buildings) vs rectangular 1909-10 school; rooted model cannot represent historic school alone
Largest discrepancy fix: held confirmed (159m merged modern campus vs 1909-10 school); pedimented arched entry + Tuscan columns strengthened on held model. Regenerated bespoke script (no procedural generator), render3 saved: render3.
