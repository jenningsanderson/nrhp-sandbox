---
nrhp_ref: '81000487'
nrhp_refs_all:
- '81000487'
name: Carter-Fortmiller House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 514 Siskiyou Blvd.
gers_id: f66a0126-80bd-402b-b215-e8c053d209a1
status: finished
publishable: true
held_reason: null
lon: -122.70805268
lat: 42.19320788
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000487.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000487.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000487
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/81000487.py
model_file: models/oregon/jackson/models-by-gers/f66a0126-80bd-402b-b215-e8c053d209a1.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.70805268
  lat: 42.19320788
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000ee48505752ad5ec0adc3d155ba1845409c3cc0ee4fad5ec0cb587e2ab8184540ba89b5534ead5ec0b8239c16bc1845404236dabb50ad5ec004cf1841be184540ee48505752ad5ec0adc3d155ba184540
  bbox:
  - -122.7081507
  - 42.1931203
  - -122.7079057
  - 42.1933061
  index_anchor_offset_m: 2.1
---

# 81000487 — Carter-Fortmiller House

514 Siskiyou Blvd., Ashland, Jackson County, Oregon.

Status **finished**. GERS `f66a0126-80bd-402b-b215-e8c053d209a1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000487.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000487 — Carter-Fortmiller House (Ashland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/81000487-Text.pdf`, `81000487-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1909 Bungalow ~40x42ft, transverse gable wood shingles, broad shed dormer front, recessed full-width east porch 4 square posts, stone/brick south chimney, shiplap; photo confirms

Model: bespoke `pipeline/manual/81000487.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 221 m2, GERS `f66a0126-80bd-402b-b215-e8c053d209a1`).
Eave 3.9 m, total 6.6 m, roof `gable`, floors/opening rows 1.
Features written in script: porch, dormerShed, chim, bay.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/81000487.py`; packet `models/oregon/by-gers/f66a0126-80bd-402b-b215-e8c053d209a1/model.gltf` +
`metadata.json` (63990 bytes, sha256 765a04da04a6…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000487-Text.pdf`), nomination photos viewed (`81000487-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 showed rear/side of transverse-gable bungalow, recessed east porch and broad shed dormer invisible; azimuth corrected to east front, invented front bay removed (bays are south/west), porch deepened. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
