---
nrhp_ref: '89000065'
nrhp_refs_all:
- '89000065'
name: Slade, J. E., House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 1209 State St.
gers_id: 4858c8af-0dcf-4864-adb1-0a0834ec5877
status: finished
publishable: true
held_reason: null
lon: -121.5237815
lat: 45.7077075
eave_height_m: 4.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000065
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000065.py
model_file: models/oregon/hood_river/models-by-gers/4858c8af-0dcf-4864-adb1-0a0834ec5877.gltf
index: models/oregon/hood_river/index.yaml
---

# 89000065 — Slade, J. E., House

1209 State St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `4858c8af-0dcf-4864-adb1-0a0834ec5877`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint 139m2 smaller than stated 45x48ft plan (201m2); modelled on footprint, plan dims may include projections/porches
- Unseen elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000065 — Slade, J. E., House (Hood River)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: English Arts/Crafts 1913-14, 1.5st rectangular 45x48ft common-bond red brick, steep intersecting gables partial returns shingles, south upper shingle room hip, 3 brick chimneys exterior east stepped north, multi-pane casements paired/bays, north State St projecting gable arched porch entry low rail, 2 north dormers, east screened brick porch. Photos north arched porch/dormers/steep brick gable

Model: bespoke `pipeline/manual/89000065.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 139 m2, GERS `4858c8af-0dcf-4864-adb1-0a0834ec5877`).
Eave 4.8 m, total 9.2 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable scaled 0.84 and north dormers reseated.
Renders: render1,
render2.

Gaps: Footprint 139m2 smaller than stated 45x48ft plan (201m2); modelled on footprint, plan dims may include projections/porches; Unseen elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89000065.py`; packet `models/oregon/by-gers/4858c8af-0dcf-4864-adb1-0a0834ec5877/model.gltf` +
`metadata.json` (63244 bytes, sha256 61db8349f32deec2…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/89000065.py`: arched north porch entry and dormers were a slab/brick roof boxes; added arch front, porch columns and dormer gablets. Regenerated; render3 viewed (render3). Verdict: Publishable.
