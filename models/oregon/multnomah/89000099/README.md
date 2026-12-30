---
nrhp_ref: '89000099'
nrhp_refs_all:
- '89000099'
name: Bagdad Theatre
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3708--26 SE Hawthorne
gers_id: 39eb5c0e-f508-4b73-bf19-78e9cc02ee4e
status: finished
publishable: true
held_reason: null
lon: -122.62553153448276
lat: 45.511822406896556
eave_height_m: 13
total_height_m: 20
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000099
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000099.py
model_file: models/oregon/multnomah/models-by-gers/39eb5c0e-f508-4b73-bf19-78e9cc02ee4e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62553153448276
  lat: 45.511822406896556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001d00000036d71f170ba85ec0b6c82c3185c14640720976b20aa85ec0394b242c85c1464066e88eb40aa85ec052dbe10a83c14640608a17b009a85ec0285c340983c146401fc99bb209a85ec01282fa3b80c146405ac7a7b60aa85ec03b01a83d80c14640834655b80aa85ec0b956d6917ec1464031d8689409a85ec090d728907ec14640ba76589709a85ec04aef1b5f7bc14640695c93c904a85ec00e338f577bc14640452a8c2d04a85ec0e5b3e1557bc14640514b732b04a85ec0a2d288997dc14640756671b504a85ec037925f9a7dc14640216816b204a85ec0c4f81f4f81c146403304b63904a85ec02f39494e81c14640ec26423404a85ec01a129c9f87c14640e6d99bce04a85ec0449149a187c146400f5949d004a85ec03f366ed685c14640c5ae48a709a85ec00fb2d1de85c14640d1cf2fa509a85ec0b460980288c14640891d328a0aa85ec05510a8a388c1464089905fe40aa85ec096d123a188c146401e95511b0ba85ec049aaa56f88c146407de2a5400ba85ec05b8b602d88c14640d1f709560ba85ec0c06a76ee87c14640d613025e0ba85ec0140dada987c14640d1f709560ba85ec05017299485c14640a76153420ba85ec08672a25d85c1464036d71f170ba85ec0b6c82c3185c14640
  bbox:
  - -122.6256938
  - 45.5115764
  - -122.6252545
  - 45.5119824
  index_anchor_offset_m: 9.31
---

# 89000099 — Bagdad Theatre

3708--26 SE Hawthorne, Portland, Multnomah County, Oregon.

Status **finished**. GERS `39eb5c0e-f508-4b73-bf19-78e9cc02ee4e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000099.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000099 — Bagdad Theatre (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: Bagdad Theatre Mission/Spanish Colonial stucco, lot-filling varied heights N 3.5st/mid 3/S 5, truncated hip red tile roof N half, flat theatre/S roofs, N storefronts tile hoods, casements blind arches balconets, vertical sign; photos viewed

Model: Overture footprint/GERS `39eb5c0e-f508-4b73-bf19-78e9cc02ee4e` roots shape/orientation/size; eave 13 m, total 16.5 m; model bbox approx 36.9 x 45.3 m plan, 18.0 m high. Packet `models/oregon/by-gers/39eb5c0e-f508-4b73-bf19-78e9cc02ee4e/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/89000099.py`, render1, render2, `models/oregon/by-gers/39eb5c0e-f508-4b73-bf19-78e9cc02ee4e/model.gltf`, `models/oregon/by-gers/39eb5c0e-f508-4b73-bf19-78e9cc02ee4e/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: vertical sign raised/enlarged (TOTAL 16.5->20), marquee awning deepened per historic photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
