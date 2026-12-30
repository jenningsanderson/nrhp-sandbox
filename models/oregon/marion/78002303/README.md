---
nrhp_ref: '78002303'
nrhp_refs_all:
- '78002303'
name: Wade, William Lincoln, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1305 John St., S.
gers_id: 3fb6968c-bdc8-40e5-9a52-7cfa3ed9164d
status: finished
publishable: true
held_reason: null
lon: -123.05035352
lat: 44.9282293
eave_height_m: 4.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002303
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
source_script: pipeline/manual/78002303.py
model_file: models/oregon/marion/models-by-gers/3fb6968c-bdc8-40e5-9a52-7cfa3ed9164d.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.05035352
  lat: 44.9282293
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000009ba0979b39c35ec0b2309f07d27646407d70e3bb39c35ec07fe7cd97cd7646405ae5531138c35ec038f35080cd764640437573f137c35ec0d67c4befd17646409ba0979b39c35ec0b2309f07d2764640
  bbox:
  - -123.0503988
  - 44.9281464
  - -123.0502895
  - 44.9282846
  index_anchor_offset_m: 1.71
---

# 78002303 — Wade, William Lincoln, House

1305 John St., S., Salem, Marion County, Oregon.

Status **finished**. GERS `3fb6968c-bdc8-40e5-9a52-7cfa3ed9164d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002303.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002303 — Wade, William Lincoln, House (Salem)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Carpenter Gothic cottage moved 1971, wood stud daylight basement concrete, front end gable centered paired 3-pane doors rounded arches diamond window Gothic trim, bracketed front porch+bay, south wing blind gable, north bay, 1/1 front windows, two-color paint. Photo east/north gable Gothic window porch bay

Model: bespoke `pipeline/manual/78002303.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 121 m2, GERS `3fb6968c-bdc8-40e5-9a52-7cfa3ed9164d`).
Eave 4.8 m, total 8.2 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: roof form/centering, feature placement, chimney/dormer seating, band/porch proportions checked against photos and adjusted.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/78002303.py`; packet `models/oregon/by-gers/3fb6968c-bdc8-40e5-9a52-7cfa3ed9164d/model.gltf` +
`metadata.json` (140711 bytes, sha256 4f97f62967b973a7…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/78002303.py`: bracketed front porch and bay were a slab; added columned porch, bay and Gothic gablet with diamond window. Regenerated; render3 viewed (render3). Verdict: Publishable.
