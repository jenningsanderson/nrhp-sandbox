---
nrhp_ref: '88001040'
nrhp_refs_all:
- '88001040'
name: Eldridge, Kersey C., House
state: oregon
county: Polk
county_slug: polk
city: Independence
address: 675 Monmouth St.
gers_id: 9b67d3c4-7a6b-42b6-8d24-f01f89ab74c8
status: finished
publishable: true
held_reason: null
lon: -123.1932331
lat: 44.8508828
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001040
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/88001040.py
model_file: models/oregon/polk/models-by-gers/9b67d3c4-7a6b-42b6-8d24-f01f89ab74c8.gltf
index: models/oregon/polk/index.yaml
---

# 88001040 — Eldridge, Kersey C., House

675 Monmouth St., Independence, Polk County, Oregon.

Status **finished**. GERS `9b67d3c4-7a6b-42b6-8d24-f01f89ab74c8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001040.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001040 — Eldridge, Kersey C., House (Independence)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Craftsman 1914, large 2st frame, daylight basement concrete, hip roof multiple projecting gables deep eaves brackets exposed rafters composition shingles, lap siding 1st/shingles 2nd beltcourse, projecting gabled porch facade offset east on brick pedestals triple columns, brick exterior chimney right of porch, porte cochere west hip roof, 6/1 sash flower boxes. Photos north front twin gables+porch+chimney

Model: bespoke `pipeline/manual/88001040.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 241 m2, GERS `9b67d3c4-7a6b-42b6-8d24-f01f89ab74c8`).
Eave 6.6 m, total 9.4 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: roof ridge snapped to longest footprint edge and scaled 0.82 after diagonal-slab render1.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/88001040.py`; packet `models/oregon/by-gers/9b67d3c4-7a6b-42b6-8d24-f01f89ab74c8/model.gltf` +
`metadata.json` (103186 bytes, sha256 95f25cb8cbc2007b…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/88001040.py`: front porch read as a floating slab and projecting front gable was a roof box; rebuilt porch on brick-pedestal columns and added the front gablet. Regenerated; render3 viewed (render3). Verdict: Publishable.
