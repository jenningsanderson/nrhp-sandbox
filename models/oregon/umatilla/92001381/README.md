---
nrhp_ref: '92001381'
nrhp_refs_all:
- '92001381'
name: LaDow Block
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 201--239 SE. Court Ave.
gers_id: e1e2106a-5d6b-4e83-990e-823f6ed64c65
status: held
publishable: false
held_reason: Footprint 188m2/23x8m fragment vs nomination two buildings with primary 200ft (61m) facade
  eight bays; only part of LaDow Block, needs rematch/multi-packet
lon: -118.7855885
lat: 45.6734908
eave_height_m: 8.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001381
quality:
  verdict: held
  held_reason: Footprint 188m2/23x8m fragment vs nomination two buildings with primary 200ft (61m) facade
    eight bays; only part of LaDow Block, needs rematch/multi-packet
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 188m2/23x8m fragment vs nomination two buildings
    with primary 200ft (61m) facade eight bays; only part of LaDow Block, needs rematch/multi-packet |
    Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/92001381.py
model_file: models/oregon/umatilla/models-by-gers/e1e2106a-5d6b-4e83-990e-823f6ed64c65.gltf
index: models/oregon/umatilla/index.yaml
---

# 92001381 — LaDow Block

201--239 SE. Court Ave., Pendleton, Umatilla County, Oregon.

Status **held** — held: Footprint 188m2/23x8m fragment vs nomination two buildings with primary 200ft (61m) facade eight bays; only part of LaDow Block, needs rematch/multi-packet. GERS `e1e2106a-5d6b-4e83-990e-823f6ed64c65`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001381.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Only fragment modelled; height step between buildings absent
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 188m2/23x8m fragment vs nomination two buildings with primary 200ft (61m) facade eight bays; only part of LaDow Block, needs rematch/multi-packet | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001381 — LaDow Block (Pendleton)**

Verdict: Held — Footprint 188m2/23x8m fragment vs nomination two buildings with primary 200ft (61m) facade eight bays; only part of LaDow Block, needs rematch/multi-packet

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/92001381-Text.pdf`, `92001381-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: two 2st brick Late Victorian Italianate buildings limestone foundation slate roof, primary 200ft facade north side Court St oriented 24deg east of south, eight storefront bays speculative commercial post office bay one, later building few feet taller; photos in PDF historic town/portrait, building views later pages

Model: bespoke `pipeline/manual/92001381.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 188 m2, GERS `e1e2106a-5d6b-4e83-990e-823f6ed64c65`).
Eave 8.0 m, total 8.8 m, roof `flat`, floors/opening rows 2,
front azimuth ~204deg. Features written in script: band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Only fragment modelled; height step between buildings absent. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/92001381.py`; packet `models/oregon/by-gers/e1e2106a-5d6b-4e83-990e-823f6ed64c65/model.gltf` +
`metadata.json` (177314 bytes, sha256 b733412fae2d…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92001381-Text.pdf`), nomination photos viewed (`92001381-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (fragment of two-building 200ft block); eight-bay pilaster rhythm and taller later-building parapet step added, held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
