---
nrhp_ref: '82003719'
nrhp_refs_all:
- '82003719'
name: Benton Hotel
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 408 SW Monroe
gers_id: 81239a3a-5c19-4f01-b035-69cec0aca8fb
status: finished
publishable: true
held_reason: null
lon: -123.26246785
lat: 44.5644659
eave_height_m: 23.0
total_height_m: 26.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003719.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003719.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003719
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint ~30.8m square/921m2 matches 101ft; upper L composed inside it, lower2
    use full footprint
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003719.py
model_file: models/oregon/benton/models-by-gers/81239a3a-5c19-4f01-b035-69cec0aca8fb.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26246785
  lat: 44.5644659
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000800000086dbebeecbd05ec011244ad63c484640f2dfcd64c9d05ec029c8748d3b484640e107e753c7d05ec0662321db43484640d2890453cdd05ec02f6013e346484640a84cd64dced05ec0f0969af3424846407e294d94ced05ec06da411d841484640e361eb63cfd05ec0f20467953e48464086dbebeecbd05ec011244ad63c484640
  bbox:
  - -123.2626581
  - 44.5643174
  - -123.262166
  - 44.5646633
  index_anchor_offset_m: 3.29
---

# 82003719 — Benton Hotel

408 SW Monroe, Corvallis, Benton County, Oregon.

Status **finished**. GERS `81239a3a-5c19-4f01-b035-69cec0aca8fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003719.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint ~30.8m square/921m2 matches 101ft; upper L composed inside it, lower2 use full footprint

## Gaps

- Render1 checked: L-notch/cornice/fire escape read correctly, no geometry change; painted foliate/medallion spandrels and sign not modeled; arcade pilasters suggested by panel rhythm
- Upper L notch placed SW (rear) per street-facade symmetry; exact notch dims estimated

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003719 Benton Hotel (Corvallis) — manual review**

GERS: 81239a3a-5c19-4f01-b035-69cec0aca8fb

### Evidence (nomination text read + photos viewed)
- Text: 7-story 101x101ft stucco, lower2 full/upper5 L-shaped, 8-bay street facades, string courses, arcade pilasters to round-arch 6th, projecting slab cornice, elevator house NE, chimney SW, north marquee, east fire escape
- Photos viewed: massive square hotel, arched top arcade, heavy cornice, storefront base, fire escape

### Gaps / simplifications
- Render1 checked: L-notch/cornice/fire escape read correctly, no geometry change; painted foliate/medallion spandrels and sign not modeled; arcade pilasters suggested by panel rhythm
- Upper L notch placed SW (rear) per street-facade symmetry; exact notch dims estimated

### Footprint
Footprint ~30.8m square/921m2 matches 101ft; upper L composed inside it, lower2 use full footprint

### Iteration
Render1 viewed against photos, largest discrepancies fixed, render2 viewed. Renders: render1, render2. Eave 23.0 m, total 26.2 m, 3334 triangles, 487176 bytes. Held: False.

### Independent review (render3, reviewer did not sculpt) — FIXED publishable
Cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed. Second story fenestration was entirely missing (lower2=ground+2nd, model jumped to 3rd); added 8+8 street /4+4 rear 2nd-floor panels, cornice projection enlarged toward text 5ft, elevator house pulled inside L. Footprint 921m2 vs 101x101ft=947m2, cut corners noted — stands. Iterations: 3. Output: 487176 bytes, 3334 tris, eave 23.0m total 26.2m. Held: False.
