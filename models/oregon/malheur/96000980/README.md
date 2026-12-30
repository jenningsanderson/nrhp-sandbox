---
nrhp_ref: '96000980'
nrhp_refs_all:
- '96000980'
name: Green Lantern Saloon
state: oregon
county: Malheur
county_slug: malheur
city: Nyssa
address: 11 S. 1st St.
gers_id: cf4b3fca-150f-4278-839a-3674f11de340
status: finished
publishable: true
held_reason: null
lon: -116.9939116
lat: 43.8762924
eave_height_m: 5.8
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000980.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000980.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000980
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
source_script: pipeline/manual/96000980.py
model_file: models/oregon/malheur/models-by-gers/cf4b3fca-150f-4278-839a-3674f11de340.gltf
index: models/oregon/malheur/index.yaml
---

# 96000980 — Green Lantern Saloon

11 S. 1st St., Nyssa, Malheur County, Oregon.

Status **finished**. GERS `cf4b3fca-150f-4278-839a-3674f11de340`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000980.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000980 — Green Lantern Saloon (Nyssa)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Green Lantern Saloon/blacksmith c1906 remodelled c1916, 1st 53x30ft concrete lower 9ft brick upper 10ft, height 19ft east facade 15.5ft west sloping built-up roof, east 3-bay wood storefront recessed central entry pipe columns I-beam sign panel corbeled brick cornice, stepped brick parapet north, additions west/south shiplap. Photos east storefront/sign panel, north stepped parapet

Model: bespoke `pipeline/manual/96000980.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 149 m2, GERS `cf4b3fca-150f-4278-839a-3674f11de340`).
Eave 5.8 m, total 5.8 m, roof `flat_roof`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: cornice band corrected from blue to trim/brick tone.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/96000980.py`; packet `models/oregon/by-gers/cf4b3fca-150f-4278-839a-3674f11de340/model.gltf` +
`metadata.json` (43115 bytes, sha256 a5cbb4b288a2c636…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/96000980.py`: stepped brick parapet and three-bay storefront were a flat slab; added stepped parapet blocks, storefront arches and roof cap. Regenerated; render3 viewed (render3). Verdict: Publishable.
