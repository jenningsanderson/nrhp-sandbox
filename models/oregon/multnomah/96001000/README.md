---
nrhp_ref: '96001000'
nrhp_refs_all:
- '96001000'
name: Broadway Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 715 Morrison St., SW
gers_id: 6cd044e9-8468-4847-ac3a-d5788861ff24
status: finished
publishable: true
held_reason: null
lon: -122.67988803333333
lat: 45.51955230000001
eave_height_m: 38.3
total_height_m: 39.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001000.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001000.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001000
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
source_script: pipeline/manual/96001000.py
model_file: models/oregon/multnomah/models-by-gers/6cd044e9-8468-4847-ac3a-d5788861ff24.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67988803333333
  lat: 45.51955230000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000dcb0b7de80ab5ec01f7ea3c27dc2464018e6a9b37fab5ec03552a51c82c24640c2a15cbf85ab5ec0e57adb4c85c2464050ccd5ea86ab5ec0d0a6d9f280c24640c2734a9b85ab5ec024bfd94180c24640dcb0b7de80ab5ec01f7ea3c27dc24640
  bbox:
  - -122.6801097
  - 45.5194629
  - -122.6796693
  - 45.519693
  index_anchor_offset_m: 2.83
---

# 96001000 — Broadway Building

715 Morrison St., SW, Portland, Multnomah County, Oregon.

Status **finished**. GERS `6cd044e9-8468-4847-ac3a-d5788861ff24`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001000.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Base/capital articulation schematic band; fire escape omitted
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001000 — Broadway Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/96001000-Text.pdf`, `96001000-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: 10st reinforced concrete white pressed brick common bond sheet-metal trim Classical base/shaft/capital, primary Morrison facade 6 bays ~18ft base 2st giant pilasters six storefronts entry second bay marble, capital 2st overhanging cornice decorative brickwork, Broadway secondary fire escape; photos S/E elevations tall white brick storefront base cornice

Model: bespoke `pipeline/manual/96001000.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 486 m2, GERS `6cd044e9-8468-4847-ac3a-d5788861ff24`).
Eave 38.3 m, total 39.2 m, roof `flat`, floors/opening rows 10,
front azimuth ~180deg. Features written in script: band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Base/capital articulation schematic band; fire escape omitted. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/96001000.py`; packet `models/oregon/by-gers/6cd044e9-8468-4847-ac3a-d5788861ff24/model.gltf` +
`metadata.json` (404712 bytes, sha256 fcde1adca6e9…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/96001000-Text.pdf`), nomination photos viewed (`96001000-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: base/shaft/capital division and overhanging cornice (Sec7/photo) were a plain shaft; base and capital bands, cornice and six-bay Morrison rhythm added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
