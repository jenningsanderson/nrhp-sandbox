---
nrhp_ref: '80003353'
nrhp_refs_all:
- '80003353'
name: Geer, R. C., Farmhouse
state: oregon
county: Marion
county_slug: marion
city: Salem
address: E of Salem at 12390 Sunnyview Rd.
gers_id: 4d2556f2-1052-4c01-9031-59cb13d7d6b7
status: finished
publishable: true
held_reason: null
lon: -122.80730243636363
lat: 44.9411367
eave_height_m: 5.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003353.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003353.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003353
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 68m2 7x10m fragment vs 63ft-long farmhouse;
    fragment only, needs rematch independentReviewNote: same-agent critical judge second/third pass (depth
    2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/80003353.py
model_file: models/oregon/marion/models-by-gers/4d2556f2-1052-4c01-9031-59cb13d7d6b7.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.80730243636363
  lat: 44.9411367
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000b0000008a7a1c61acb35ec0da9bce047978464047c7d5c8aeb35ec0aae91fe97878464024360eabaeb35ec077baf3c4737846408c417111a9b35ec03c5a8b05747846406efab31fa9b35ec0f3a1557776784640c25a6bdea7b35ec06a1a6f867678464086b5e7e8a7b35ec0106d1162787846408698a663a9b35ec06f754a5178784640745bc75da9b35ec0f9bab14577784640fbbf3456acb35ec0220c4d23777846408a7a1c61acb35ec0da9bce0479784640
  bbox:
  - -122.807543
  - 44.941033
  - -122.8071209
  - 44.9411932
  index_anchor_offset_m: 5.96
---

# 80003353 — Geer, R. C., Farmhouse

E of Salem at 12390 Sunnyview Rd., Salem, Marion County, Oregon.

Status **finished**. GERS `4d2556f2-1052-4c01-9031-59cb13d7d6b7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003353.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Lobe delineation assumptive within farmstead polygon

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 68m2 7x10m fragment vs 63ft-long farmhouse; fragment only, needs rematch independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003353 — Geer, R. C., Farmhouse (Salem)**

Verdict: HELD — Footprint 68m2 7x10m fragment vs 63ft-long farmhouse; fragment only, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Federal farmhouse 2st front wing 36ft +1.5st back wing total 63ft, shiplap, gable roofs, 8ft embracing porch; photo long porch front

Model: bespoke `pipeline/manual/80003353.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 68 m2, GERS `4979e1d9-786c-4f3d-af2d-568e8add3d26`).
Eave 5.8 m, total 8.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx-2,b.cy,9.0); chimney_at(b,b.cx+2,b.cy,9.0)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/80003353.py`; packet `models/oregon/by-gers/4979e1d9-786c-4f3d-af2d-568e8add3d26/model.gltf` +
`metadata.json` (77610 bytes, sha256 d8d4422e69ca…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; embracing porch narrowed, azimuth to front. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
