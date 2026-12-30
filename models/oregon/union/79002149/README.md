---
nrhp_ref: '79002149'
nrhp_refs_all:
- '79002149'
- '99000948'
name: U.S. Post Office and Federal Building
state: oregon
county: Union
county_slug: union
city: La Grande
address: 1010 Adams St.
gers_id: 365d3fd2-6753-4192-82cd-a865123ce190
status: finished
publishable: true
held_reason: null
lon: -118.09579603333333
lat: 45.32909865
eave_height_m: 8.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002149
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED
    from publishable by reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/79002149.py
model_file: models/oregon/union/models-by-gers/365d3fd2-6753-4192-82cd-a865123ce190.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -118.09579603333333
  lat: 45.32909865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000003ee0cb8e1e865dc01ee626c522aa4640558f8f7120865dc076f7a52325aa46407c2aa73d25865dc00f5fcbd01daa4640fa23b14923865dc0ce61084a1baa4640f4c29d0b23865dc09934a1a41baa46403ee0cb8e1e865dc01ee626c522aa4640
  bbox:
  - -118.096023
  - 45.3289578
  - -118.0956151
  - 45.3292584
  index_anchor_offset_m: 2.11
---

# 79002149 — U.S. Post Office and Federal Building

1010 Adams St., La Grande, Union County, Oregon.

Status **finished**. GERS `365d3fd2-6753-4192-82cd-a865123ce190`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002149.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Balustrade/quoin detail schematic band
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED from publishable by reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002149 — U.S. Post Office and Federal Building (La Grande)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/79002149-Text.pdf`, `79002149-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: 2st+basement rectangular dark-red Flemish-bond brick, stone string course/sills/lintels/keystones, quoins, low hipped metal roof small rounded dormers hidden by parapet/balustrade over wood cornice, entrances Adams Ave (north)+4th St, 5-bay main facade recessed centre; photos Adams facade

Model: bespoke `pipeline/manual/79002149.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 422 m2, GERS `365d3fd2-6753-4192-82cd-a865123ce190`).
Eave 8.6 m, total 10.2 m, roof `hip`, floors/opening rows 2,
front azimuth ~0deg. Features written in script: band, chimney1, dormer3.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Balustrade/quoin detail schematic band. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/79002149.py`; packet `models/oregon/by-gers/365d3fd2-6753-4192-82cd-a865123ce190/model.gltf` +
`metadata.json` (139353 bytes, sha256 7d467107ed35…).

### Independent review (separate agent, did not sculpt)
Verdict: held (DEMOTED from publishable by reviewer)
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/79002149-Text.pdf`), nomination photos viewed (`79002149-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: DEMOTED publishable->held: footprint 422m2 rectangle ~33.7x12.3m (110x40ft) contradicts Sec7 80x47ft building; parapet/balustrade hiding low hip added, dormers (hidden by parapet) removed, single east chimney retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
