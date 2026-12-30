---
nrhp_ref: '81000096'
nrhp_refs_all:
- '81000096'
name: Crater Lake Lodge
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: Crater Lake National Park
gers_id: 6cb02763-7475-4b85-a462-bf733798d355
status: finished
publishable: true
held_reason: null
lon: -122.1408809
lat: 42.9098336
eave_height_m: 9.6
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000096
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/81000096.py
model_file: models/oregon/klamath/models-by-gers/6cb02763-7475-4b85-a462-bf733798d355.gltf
index: models/oregon/klamath/index.yaml
---

# 81000096 — Crater Lake Lodge

Crater Lake National Park, Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `6cb02763-7475-4b85-a462-bf733798d355`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000096.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000096 — Crater Lake Lodge (Klamath Falls)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/81000096-Text.pdf`, `81000096-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: Crater Lake Lodge stone rubble ground floor lobby/lounge/dining + kitchen wing, shingle upper, steep 12/12 roof jerkinhead ends shed dormers 3rd/4th rows, 3 stone chimneys, annex wings 1922; photo long stone/shingle lodge dormers

Model: bespoke `pipeline/manual/81000096.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 1386 m2, GERS `6cb02763-7475-4b85-a462-bf733798d355`).
Eave 9.6 m, total 15.0 m, roof `gable`, floors/opening rows 3.
Features written in script: stonebase, dormers, chim.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/81000096.py`; packet `models/oregon/by-gers/6cb02763-7475-4b85-a462-bf733798d355/model.gltf` +
`metadata.json` (450652 bytes, sha256 fa4511433d9b…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000096-Text.pdf`), nomination photos viewed (`81000096-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: brown slab hid stone ground floor, shingle upper walls and shed dormer rows; stone band raised to ground-floor height, wall shingles lightened vs roof, azimuth to south front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
