---
nrhp_ref: '82003741'
nrhp_refs_all:
- '82003741'
name: Ayer-Shea House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1809 NW Johnson St.
gers_id: e282d1c6-bb03-4762-96f9-1873d49e1015
status: finished
publishable: true
held_reason: null
lon: -122.68975905714287
lat: 45.528783
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003741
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
source_script: pipeline/manual/82003741.py
model_file: models/oregon/multnomah/models-by-gers/e282d1c6-bb03-4762-96f9-1873d49e1015.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68975905714287
  lat: 45.528783
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000008ffa905c23ac5ec0bf171527adc34640ee30dc6f23ac5ec06478ec67b1c346406a183e2226ac5ec088c4984fb1c3464058db5e1c26ac5ec0cae77008b0c346407b9a385e26ac5ec00ba9ec05b0c346406341615026ac5ec0b9e4130dadc346408ffa905c23ac5ec0bf171527adc34640
  bbox:
  - -122.6898418
  - 45.5287186
  - -122.6896583
  - 45.5288515
  index_anchor_offset_m: 2.06
---

# 82003741 — Ayer-Shea House

1809 NW Johnson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e282d1c6-bb03-4762-96f9-1873d49e1015`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003741.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003741 — Ayer-Shea House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival 1892 Whidden&Lewis, 2.5st square 42x41ft basement brick, south front Johnson terrace, weatherboards wide cornerboards, hipped composition roof dormer each facet pedimented street 6/6, elaborate cornice modillions, shutters, south pair semicircular bays, cylindrical Tuscan portico balustrade urns, tall brick chimneys flared. Photos south bays/portico/dormer

Model: bespoke `pipeline/manual/82003741.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 198 m2, GERS `e282d1c6-bb03-4762-96f9-1873d49e1015`).
Eave 7.0 m, total 10.2 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: hip scaled 0.92 and south dormer reseated.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/82003741.py`; packet `models/oregon/by-gers/e282d1c6-bb03-4762-96f9-1873d49e1015/model.gltf` +
`metadata.json` (98783 bytes, sha256 e960bc7ab05e8773…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/82003741.py`: cylindrical Tuscan portico was a slab between the semicircular bays; added columned portico and pedimented dormer gablet. Regenerated; render3 viewed (render3). Verdict: Publishable.
