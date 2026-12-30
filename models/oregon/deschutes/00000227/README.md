---
nrhp_ref: '00000227'
nrhp_refs_all:
- '00000227'
name: Jones, Simpson E., House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 1535 NW Awbrey Rd.
gers_id: ee02c82a-3f12-4f40-86d3-12f38e78e453
status: held
publishable: false
held_reason: Footprint 201m2 rectangle 18.6x10.7m vs nomination 25x46ft (107m2)+porch/bay (~125m2); merges
  garage/addition; needs rematch
lon: -121.3160815
lat: 44.0631955
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000227
quality:
  verdict: held
  held_reason: Footprint 201m2 rectangle 18.6x10.7m vs nomination 25x46ft (107m2)+porch/bay (~125m2);
    merges garage/addition; needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/00000227.py
model_file: models/oregon/deschutes/models-by-gers/ee02c82a-3f12-4f40-86d3-12f38e78e453.gltf
index: models/oregon/deschutes/index.yaml
---

# 00000227 — Jones, Simpson E., House

1535 NW Awbrey Rd., Bend, Deschutes County, Oregon.

Status **held** — held: Footprint 201m2 rectangle 18.6x10.7m vs nomination 25x46ft (107m2)+porch/bay (~125m2); merges garage/addition; needs rematch. GERS `ee02c82a-3f12-4f40-86d3-12f38e78e453`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000227.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 201m2 rectangle 18.6x10.7m vs nomination 25x46ft (107m2)+porch/bay (~125m2); merges garage/addition; needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000227 — Jones, Simpson E., House (Bend)**

Verdict: Held for rematch
Held reason: Footprint 201m2 rectangle 18.6x10.7m vs nomination 25x46ft (107m2)+porch/bay (~125m2); merges garage/addition; needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1924 Craftsman Bungalow 1st rectangular 25x46ft, SE porch 10.5x9.5ft S bay, clapboard lower flared stringcourse cedar shingle upper, battered water table, basalt chimneys + porch column bases, gable roofs; photo front gable porch stone piers

Model: bespoke `pipeline/manual/00000227.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 201 m2, GERS `ee02c82a-3f12-4f40-86d3-12f38e78e453`).
Eave 3.6 m, total 6.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
basalt stone chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD packet excluded from manifest by coordinator.

Files: script `pipeline/manual/00000227.py`; packet `models/oregon/by-gers/ee02c82a-3f12-4f40-86d3-12f38e78e453/model.gltf` +
`metadata.json` (64181 bytes, sha256 1b57781395ec…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/00000227-Text.pdf), nomination photos viewed (conflation/oregon/cache/00000227-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: held confirmed; floating chimney moved onto roof, front gable narrowed, basalt porch piers added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
