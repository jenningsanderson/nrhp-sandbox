---
nrhp_ref: '79002078'
nrhp_refs_all:
- '79002078'
name: Newell, Edwin, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 591 SW G St
gers_id: cf26a724-59da-4a1f-b421-0810ed775d69
status: finished
publishable: true
held_reason: null
lon: -123.33478555454545
lat: 42.44023149090909
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002078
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
source_script: pipeline/manual/79002078.py
model_file: models/oregon/josephine/models-by-gers/cf26a724-59da-4a1f-b421-0810ed775d69.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.33478555454545
  lat: 42.44023149090909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000f24d89da6cd55ec00e7a803859384540e17206906bd55ec079baa9375938454016139b8f6bd55ec08a4d75125b384540daaf96966cd55ec01f0d4c135b384540daaf96966cd55ec0e3361ac05b38454045bc75fe6dd55ec0e3361ac05b3845400f1ce1fe6dd55ec07a4a1817583845400f1945c56ed55ec00e0aef17583845400f1945c56ed55ec038d1538957384540f24d89da6cd55ec0a4117d8857384540f24d89da6cd55ec00e7a803859384540
  bbox:
  - -123.3348859
  - 42.4401713
  - -123.33469
  - 42.4403
  index_anchor_offset_m: 2.78
---

# 79002078 — Newell, Edwin, House

591 SW G St, Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `cf26a724-59da-4a1f-b421-0810ed775d69`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002078.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002078 — Newell, Edwin, House (Grants Pass)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/79002078-Text.pdf` / `79002078-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Frame 2st T-plan drop siding, shingled gables, north front, porch+upper balcony inside corner, tall paired windows, kitchen ell+lean-to rear, 2 stove flues; photo N.

Model: bespoke `pipeline/manual/79002078.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `cf26a724-59da-4a1f-b421-0810ed775d69` (queue area 133 m2, height 6.533694744110107, floors None, score 75.0). Eave 6.8 m, total 10.0 m, 2 modelled storey(s), roof form `cross`, front compass 90deg. Per-edge opening panels and features (porch, balcony, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/79002078.py`; packet `models/oregon/by-gers/cf26a724-59da-4a1f-b421-0810ed775d69/` (metadata.json + model.gltf only, 96250 bytes, sha256 15c78efb516e334d...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: porch with upper balcony inside T corner token-sized; two-tier wide porch/balcony added.

Regenerated from bespoke `pipeline/manual/79002078.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
