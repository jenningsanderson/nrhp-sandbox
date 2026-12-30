---
nrhp_ref: '81000506'
nrhp_refs_all:
- '81000506'
name: Cross, Curtis, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1635 Fairmount Ave., S.
gers_id: 0b593b39-5027-4e42-a683-d507e2977ec1
status: finished
publishable: true
held_reason: null
lon: -123.0492296
lat: 44.925058
eave_height_m: 6.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000506.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000506.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000506
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000506.py
model_file: models/oregon/marion/models-by-gers/0b593b39-5027-4e42-a683-d507e2977ec1.gltf
index: models/oregon/marion/index.yaml
---

# 81000506 — Cross, Curtis, House

1635 Fairmount Ave., S., Salem, Marion County, Oregon.

Status **finished**. GERS `0b593b39-5027-4e42-a683-d507e2977ec1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000506.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000506 — Cross, Curtis, House (Salem)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/81000506-Text.pdf` / `81000506-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Mediterranean 2st stucco, eaveless hip red mission tile, east formal facade, central entry, shutters+iron balconets, solarium south round arch, arcaded loggia north; photos E 1926/construction.

Model: bespoke `pipeline/manual/81000506.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `0b593b39-5027-4e42-a683-d507e2977ec1` (queue area 240 m2, height None, floors None, score 75.0). Eave 6.8 m, total 8.8 m, 2 modelled storey(s), roof form `hip`, front compass 0deg. Per-edge opening panels and features (arch, balcony, loggia) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/81000506.py`; packet `models/oregon/by-gers/0b593b39-5027-4e42-a683-d507e2977ec1/` (metadata.json + model.gltf only, 141859 bytes, sha256 0f896ad27929db5d...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: arcaded loggia/solarium arches absent; twin arched fronts + entry porch added.

Regenerated from bespoke `pipeline/manual/81000506.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
