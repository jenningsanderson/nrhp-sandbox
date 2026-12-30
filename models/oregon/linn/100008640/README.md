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
lon: -123.16023143076924
lat: 44.59990252307693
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
anchor:
  lon: -123.16023143076924
  lat: 44.59990252307693
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000061246a5842ca5ec0066e3887c64c46408c7ed9e23fca5ec00ba139a1c64c4640337b8fe93fca5ec08ec1d4e0c74c464009d16bfd3eca5ec088bce5eac74c46405de6cf123fca5ec080ed050bcc4c46408690f3fe3fca5ec01bb2cb01cc4c46402d8da90540ca5ec09dd26641cd4c464002333a7b42ca5ec0979f6527cd4c4640c676ad7342ca5ec0fd0eeac7cb4c4640a2e2491c43ca5ec0c1525dc0cb4c4640192d510743ca5ec0d5592db0c74c46403dc1b45e42ca5ec07c56e3b6c74c464061246a5842ca5ec0066e3887c64c4640
  bbox:
  - -123.1603461
  - 44.5998086
  - -123.1600946
  - 44.6000139
  index_anchor_offset_m: 1.17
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
