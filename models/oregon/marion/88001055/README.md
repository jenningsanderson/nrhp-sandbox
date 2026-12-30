---
nrhp_ref: '88001055'
nrhp_refs_all:
- '88001055'
name: Oregon State Capitol
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 255 Capitol St. NE
gers_id: 4f9c4514-f938-4213-b1a6-007c1beb4ec5
status: finished
publishable: true
held_reason: null
lon: -123.0287534
lat: 44.9392867
eave_height_m: 16
total_height_m: 51
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001055
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/88001055.py
model_file: models/oregon/marion/models-by-gers/4f9c4514-f938-4213-b1a6-007c1beb4ec5.gltf
index: models/oregon/marion/index.yaml
---

# 88001055 — Oregon State Capitol

255 Capitol St. NE, Salem, Marion County, Oregon.

Status **finished**. GERS `4f9c4514-f938-4213-b1a6-007c1beb4ec5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001055.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001055 — Oregon State Capitol (Salem, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: Oregon State Capitol 1936-38 +1977 expansion in footprint: marble Stripped Classical block, flat roofs, tall narrow casements, N entrance/portico, central cylindrical drum with shallow dome and Oregon Pioneer statue; photos viewed

Model: Overture footprint/GERS `4f9c4514-f938-4213-b1a6-007c1beb4ec5` roots shape/orientation/size; eave 16 m, total 31 m; model bbox approx 61.2 x 74.4 m plan, 31.0 m high. Packet `models/oregon/by-gers/4f9c4514-f938-4213-b1a6-007c1beb4ec5/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/88001055.py`, render1, render2, `models/oregon/by-gers/4f9c4514-f938-4213-b1a6-007c1beb4ec5/model.gltf`, `models/oregon/by-gers/4f9c4514-f938-4213-b1a6-007c1beb4ec5/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: rotunda rebuilt per Sec7: four set-back pedestals, cylindrical drum 43ft to recessed parapet, pedestal+statue, TOTAL 31->51m (168ft to statue), marble not brown. Regenerated bespoke script (no procedural generator), render3 saved: render3.
