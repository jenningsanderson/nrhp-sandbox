---
nrhp_ref: '85001177'
nrhp_refs_all:
- '85001177'
name: Page, Judge C. H., House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1393 Franklin Ave.
gers_id: 24d2aaef-eae1-40aa-a058-0c8a57cc679e
status: finished
publishable: true
held_reason: null
lon: -123.82861246
lat: 46.18678994
eave_height_m: 6.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001177
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85001177.py
model_file: models/oregon/clatsop/models-by-gers/24d2aaef-eae1-40aa-a058-0c8a57cc679e.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.82861246
  lat: 46.18678994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000af754e5807f55ec070bd5c7aea17474067c0b40309f55ec0ed0c535bea174740c6c8edf208f55ec0efa83121e61747400e7e874707f55ec0379dae38e6174740af754e5807f55ec070bd5c7aea174740
  bbox:
  - -123.8286752
  - 46.1867105
  - -123.8285693
  - 46.1868432
  index_anchor_offset_m: 1.67
---

# 85001177 — Page, Judge C. H., House

1393 Franklin Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `24d2aaef-eae1-40aa-a058-0c8a57cc679e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001177.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bracket ornament schematic
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85001177 — Page, Judge C. H., House (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/85001177-Text.pdf`, `85001177-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Italianate 2st oriented north, low-profile hip roof overhanging eaves decorative brackets horizontal shiplap, two-story bay north front segmental-arched windows, one-story bay east, small flat-roof entrance porch balcony decorated columns, dining porch east hipped turned columns; photos NE/NW bays bracketed eaves porch balcony

Model: bespoke `pipeline/manual/85001177.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 113 m2, GERS `24d2aaef-eae1-40aa-a058-0c8a57cc679e`).
Eave 6.8 m, total 8.2 m, roof `hip`, floors/opening rows 2,
front azimuth ~0deg. Features written in script: bay, porch, balcony, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Bracket ornament schematic. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/85001177.py`; packet `models/oregon/by-gers/24d2aaef-eae1-40aa-a058-0c8a57cc679e/model.gltf` +
`metadata.json` (83710 bytes, sha256 4273ffd47cab…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/85001177-Text.pdf`), nomination photos viewed (`85001177-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: one-story bay on east side and entrance porch balcony (Sec7/photo) were missing; east bay added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
