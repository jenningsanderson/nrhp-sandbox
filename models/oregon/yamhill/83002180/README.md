---
nrhp_ref: '83002180'
nrhp_refs_all:
- '83002180'
name: Fenton, Frank W., House
state: oregon
county: Yamhill
county_slug: yamhill
city: McMinnville
address: 434 N. Evans St.
gers_id: 3ef20b2f-8587-4cc9-92bf-8af0423e0048
status: finished
publishable: true
held_reason: null
lon: -123.19416955
lat: 45.21124404
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002180
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/83002180.py
model_file: models/oregon/yamhill/models-by-gers/3ef20b2f-8587-4cc9-92bf-8af0423e0048.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.19416955
  lat: 45.21124404
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000a0000005e352acb6bcc5ec0471163e30b9b4640b058c3456ecc5ec0d6cb4aee0b9b4640e5f857456ecc5ec0e30973710a9b4640151e34bb6ecc5ec04e4a9c700a9b46404abec8ba6ecc5ec03de5e2b9089b4640bc90b3556ecc5ec03de5e2b9089b4640f13048556ecc5ec04a230b3d079b4640941d763a6bcc5ec01a9f6e45079b4640a55a55406bcc5ec0719010e50b9b46405e352acb6bcc5ec0471163e30b9b4640
  bbox:
  - -123.1942585
  - 45.2111584
  - -123.1940447
  - 45.2113016
  index_anchor_offset_m: 2.55
---

# 83002180 — Fenton, Frank W., House

434 N. Evans St., McMinnville, Yamhill County, Oregon.

Status **finished**. GERS `3ef20b2f-8587-4cc9-92bf-8af0423e0048`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002180.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Oversize vs ground plan labelled

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002180 — Fenton, Frank W., House (McMinnville)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st balloon frame 36x40ft, low hip broad eaves brackets, 2 brick chimneys, front gable dormers, oriel+polygonal bay, veranda; photo hip roof porch

Model: bespoke `pipeline/manual/83002180.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 243 m2, GERS `3ef20b2f-8587-4cc9-92bf-8af0423e0048`).
Eave 7.0 m, total 10.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.35,w=2.2,h0=6.8,h=9.4); gablet(b,FRONT,t=0.62,w=2.2,h0=6.8,h=9.4); chimney_at(b,b.cx+4,b.cy,10.8)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/83002180.py`; packet `models/oregon/by-gers/3ef20b2f-8587-4cc9-92bf-8af0423e0048/model.gltf` +
`metadata.json` (112935 bytes, sha256 a85e589b7bf1…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: DEMOTED by reviewer; veranda+dormers moved from east rear edge7 to west principal facade edge3, 1-story polygonal bay to south edge6, oriel to north edge0, azimuth to west front. Regenerated bespoke script; render3: render3. Verdict: HELD (demoted by reviewer, footprint contradicts nomination).
