---
nrhp_ref: '100008640'
nrhp_refs_all:
- '100008640'
name: Riverside Community Hall
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 35293 Riverside Dr. SW
gers_id: 51cb8686-11bc-43ec-a974-83f552ce24f2
status: finished
publishable: true
held_reason: null
lon: -123.1602204
lat: 44.5999095
eave_height_m: 5.5
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008640
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100008640.py
model_file: models/oregon/linn/models-by-gers/51cb8686-11bc-43ec-a974-83f552ce24f2.gltf
index: models/oregon/linn/index.yaml
---

# 100008640 — Riverside Community Hall

35293 Riverside Dr. SW, Albany, Linn County, Oregon.

Status **finished**. GERS `51cb8686-11bc-43ec-a974-83f552ce24f2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100008640.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination PDFs not digitized (PNG placeholders); substitute sources labelled, unseen elevations inferred from footprint/photo
- Colours from substitute colour photo

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100008640 — Riverside Community Hall (Albany, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Substitute sources (nomination PDFs not digitized): OPRD Heritage update photo/description and Albany Visitors venue description, both viewed; labelled substitute in metadata.

Evidence: SUBSTITUTE (nomination PDFs not digitized): 1921 Craftsman community hall, white wood, front gable, open eaves/kneebraces, two-story ballroom over basement, cross-plan footprint; OPRD photo + venue description viewed

Model: Overture footprint/GERS `51cb8686-11bc-43ec-a974-83f552ce24f2` roots shape/orientation/size; eave 5.5 m, total 9.0 m; model bbox approx 20.4 x 24.9 m plan, 9.0 m high. Packet `models/oregon/by-gers/51cb8686-11bc-43ec-a974-83f552ce24f2/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Nomination PDFs not digitized (PNG placeholders); substitute sources labelled, unseen elevations inferred from footprint/photo; Colours from substitute colour photo

Files: `pipeline/manual/100008640.py`, render1, render2, `models/oregon/by-gers/51cb8686-11bc-43ec-a974-83f552ce24f2/model.gltf`, `models/oregon/by-gers/51cb8686-11bc-43ec-a974-83f552ce24f2/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: substitute sources re-read and substitute exterior photo viewed (OPRD Heritage update + Albany Visitors venue; nomination PDFs not digitized, labelled substitute).
Largest discrepancy fix: substitute photo viewed: small gabled entry hood/sign pediment added, wide porch corrected to narrow entry porch, spurious crests/chimney removed, raised basement band + open-eave kneebrace band (Craftsman, OPRD/venue substitute). Regenerated bespoke script (no procedural generator), render3 saved: render3.
