---
nrhp_ref: '84003100'
nrhp_refs_all:
- '84003100'
name: Beeks, Silas Jacob N., House
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: NE of Forest Grove
gers_id: 90746435-abcf-4de4-9d4a-5069de3c735f
status: finished
publishable: true
held_reason: null
lon: -123.0744098
lat: 45.54815634
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003100
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84003100.py
model_file: models/oregon/washington/models-by-gers/90746435-abcf-4de4-9d4a-5069de3c735f.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -123.0744098
  lat: 45.54815634
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000083bc5aac1c45ec043a3e0ce2ac64640fc19deacc1c45ec0dd335c2e2cc6464072bad16cc3c45ec0ccf67c282cc646407edbb86ac3c45ec04f7fac962ac646402a053818c5c45ec0d201a4912ac64640cbe5f516c5c45ec0140bd7fe29c6464095ccfb49c6c45ec0c10c7cfb29c64640d68d7747c6c45ec0aaa2d34e28c646402593533bc3c45ec00fde0d5828c646402593533bc3c45ec003780b2428c6464091c2ab9bc1c45ec0eb353d2828c6464085a1c49dc1c45ec0a30d767929c6464091668753c1c45ec038cd4c7a29c646408545a055c1c45ec0d862b7cf2ac64640083bc5aac1c45ec043a3e0ce2ac64640
  bbox:
  - -123.0746026
  - 45.5481
  - -123.0742997
  - 45.5482233
  index_anchor_offset_m: 1.06
---

# 84003100 — Beeks, Silas Jacob N., House

NE of Forest Grove, Forest Grove, Washington County, Oregon.

Status **finished**. GERS `90746435-abcf-4de4-9d4a-5069de3c735f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003100.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003100 — Beeks, Silas Jacob N., House (Forest Grove)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st Carpenter Gothic L-plan east facade, steep gable, front/side porches, pointed-arch gable window, 1848 wing incorporated; photo east elevation c1910

Model: bespoke `pipeline/manual/84003100.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 215 m2, GERS `90746435-abcf-4de4-9d4a-5069de3c735f`).
Eave 4.6 m, total 8.4 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: Carpenter Gothic gable shallow over L footprint; ridge raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84003100.py`; packet `models/oregon/by-gers/90746435-abcf-4de4-9d4a-5069de3c735f/model.gltf` +
`metadata.json` (117691 bytes, sha256 7093f41216b7…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: central triangular dormer with pointed-arch balcony door and split-column porch missing under low fan roof; steep front gablet, arch and columned porch added.

Regenerated from bespoke `pipeline/manual/84003100.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
