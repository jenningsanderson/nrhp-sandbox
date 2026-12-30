---
nrhp_ref: '89000100'
nrhp_refs_all:
- '89000100'
name: Webb, Alfred, Investment Properties
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1503--17 SE Belmont and 822 SE 15th
gers_id: 9a4b39fa-a323-4fb8-abc1-aa896eae8152
status: held
publishable: false
held_reason: Listing is multiple Queen Anne investment cottages (1503-17 SE Belmont and 822 SE 15th, four
  cottages block); single 122m2 footprint is one cottage fragment, needs multi-packet
lon: -122.650165
lat: 45.5166718
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000100
quality:
  verdict: held
  held_reason: Listing is multiple Queen Anne investment cottages (1503-17 SE Belmont and 822 SE 15th,
    four cottages block); single 122m2 footprint is one cottage fragment, needs multi-packet
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-ensemble-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Listing is multiple Queen Anne investment cottages
    (1503-17 SE Belmont and 822 SE 15th, four cottages block); single 122m2 footprint is one cottage fragment,
    needs multi-packet | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/89000100.py
model_file: models/oregon/multnomah/models-by-gers/9a4b39fa-a323-4fb8-abc1-aa896eae8152.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000100 — Webb, Alfred, Investment Properties

1503--17 SE Belmont and 822 SE 15th, Portland, Multnomah County, Oregon.

Status **held** — held: Listing is multiple Queen Anne investment cottages (1503-17 SE Belmont and 822 SE 15th, four cottages block); single 122m2 footprint is one cottage fragment, needs multi-packet. GERS `9a4b39fa-a323-4fb8-abc1-aa896eae8152`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000100.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-ensemble-fragment

## Gaps

- Other cottages absent
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Listing is multiple Queen Anne investment cottages (1503-17 SE Belmont and 822 SE 15th, four cottages block); single 122m2 footprint is one cottage fragment, needs multi-packet | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000100 — Webb, Alfred, Investment Properties (Portland)**

Verdict: Held — Listing is multiple Queen Anne investment cottages (1503-17 SE Belmont and 822 SE 15th, four cottages block); single 122m2 footprint is one cottage fragment, needs multi-packet

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/89000100-Text.pdf`, `89000100-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Queen Anne cottages brick foundation full basement elevated, asymmetrical intersecting gables small flat centre, gables over polygonal bays west/south diagonal/fishscale shingles, front porch truncated hip turned column spindlework frieze, bevelled shiplap, narrow 1-over-1 sash, 2 red brick chimneys; photos south gable bay porch stairs

Model: bespoke `pipeline/manual/89000100.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 122 m2, GERS `9a4b39fa-a323-4fb8-abc1-aa896eae8152`).
Eave 4.6 m, total 7.4 m, roof `gable_perp`, floors/opening rows 1,
front azimuth ~180deg. Features written in script: porch, bay, chimney2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Other cottages absent. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89000100.py`; packet `models/oregon/by-gers/9a4b39fa-a323-4fb8-abc1-aa896eae8152/model.gltf` +
`metadata.json` (55470 bytes, sha256 d8ec0652d094…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000100-Text.pdf`), nomination photos viewed (`89000100-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (multi-cottage ensemble fragment); elevated brick foundation and gable over south bay (Sec7/photo) added, held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
