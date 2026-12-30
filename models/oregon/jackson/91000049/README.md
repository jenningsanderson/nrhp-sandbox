---
nrhp_ref: '91000049'
nrhp_refs_all:
- '91000049'
name: Reames, Alfred Evan, House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 816 W. Tenth St.
gers_id: bc1e02be-6b2f-4019-acef-7edbd7726792
status: held
publishable: false
held_reason: Footprint 467m2/26.7x35.9m far oversize vs boxy 2.5st house (~3600sqft total); merges adjacent
  mass/lot structures, needs rematch/split
lon: -122.8799411
lat: 42.3216163
eave_height_m: 4.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000049
quality:
  verdict: held
  held_reason: Footprint 467m2/26.7x35.9m far oversize vs boxy 2.5st house (~3600sqft total); merges adjacent
    mass/lot structures, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/91000049.py
model_file: models/oregon/jackson/models-by-gers/bc1e02be-6b2f-4019-acef-7edbd7726792.gltf
index: models/oregon/jackson/index.yaml
---

# 91000049 — Reames, Alfred Evan, House

816 W. Tenth St., Medford, Jackson County, Oregon.

Status **held** — held: Footprint 467m2/26.7x35.9m far oversize vs boxy 2.5st house (~3600sqft total); merges adjacent mass/lot structures, needs rematch/split. GERS `bc1e02be-6b2f-4019-acef-7edbd7726792`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000049.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000049 — Reames, Alfred Evan, House (Medford)**

Verdict: HELD — do not publish as sited (pending separate reviewer)
Held reason: Footprint 467m2/26.7x35.9m far oversize vs boxy 2.5st house (~3600sqft total); merges adjacent mass/lot structures, needs rematch/split

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Dutch Colonial Revival 1926, 2.5st boxy ~3600sqft cement stem, south front Tenth, gambrel composition long shed dormers N/S, wood shingle above/weatherboard 1st, covered front porch columns small gable. Photos south entry, east bay/gambrel (early, partial)

Model: bespoke `pipeline/manual/91000049.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 467 m2, GERS `bc1e02be-6b2f-4019-acef-7edbd7726792`).
Eave 4.8 m, total 9.6 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gambrel scaled 0.62 over merged footprint (held).
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/91000049.py`; packet `models/oregon/by-gers/bc1e02be-6b2f-4019-acef-7edbd7726792/model.gltf` +
`metadata.json` (177219 bytes, sha256 c9db24b6f3f2e01c…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/91000049.py`: gambrel prism covered only part of the oversize footprint leaving hollow walls; ear-clipped cap at eave, columned porch and long shed dormer. Still held. Regenerated; render3 viewed (render3). Verdict: HELD — Footprint 467m2/26.7x35.9m far oversize vs boxy 2.5st house (~3600sqft total); merges adjacent mass/lot structures, needs rematch/split.
