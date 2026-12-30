---
nrhp_ref: '87000406'
nrhp_refs_all:
- '87000406'
name: Sigler House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 521 Ferry St.
gers_id: 4b22f351-d504-40ca-b55a-0e197e901385
status: finished
publishable: true
held_reason: null
lon: -123.07889438571429
lat: 45.21922544285714
eave_height_m: 5.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000406.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000406.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000406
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
source_script: pipeline/manual/87000406.py
model_file: models/oregon/yamhill/models-by-gers/4b22f351-d504-40ca-b55a-0e197e901385.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07889438571429
  lat: 45.21922544285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000940733b70cc55ec01d5e6b4a0d9c46407d8681f80ac55ec0cf5ec7c90e9c4640f42911f20bc55ec062fec00b119c464041f2cea10cc55ec051099975109c464064f6c3190dc55ec0c1be428b119c46402eafb7280ec55ec0b672e5a2109c4640940733b70cc55ec01d5e6b4a0d9c4640
  bbox:
  - -123.0789892
  - 45.2191556
  - -123.0787946
  - 45.2192854
  index_anchor_offset_m: 0.4
---

# 87000406 — Sigler House

521 Ferry St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `4b22f351-d504-40ca-b55a-0e197e901385`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000406.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Survey text brief; stained glass not literal
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000406 — Sigler House (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/87000406-Text.pdf`, `87000406-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination survey: Queen Anne 1904 irregular 1.5st 28x42ft two irregular front bays, beveled horizontal siding fancy-cut shingles gable ends, hip roof gable projections boxed eaves returns, 1-over-1 sash lambs-tongues, multipane stained glass centre front, front porch turned columns wood railing; photo hip+gables porch bay

Model: bespoke `pipeline/manual/87000406.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 113 m2, GERS `4b22f351-d504-40ca-b55a-0e197e901385`).
Eave 5.0 m, total 8.2 m, roof `hip`, floors/opening rows 2,
front azimuth ~180deg. Features written in script: porch, bay, chimney1, dormer1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Survey text brief; stained glass not literal. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/87000406.py`; packet `models/oregon/by-gers/4b22f351-d504-40ca-b55a-0e197e901385/model.gltf` +
`metadata.json` (90464 bytes, sha256 a0d020b717ba…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000406-Text.pdf`), nomination photos viewed (`87000406-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: hip roof has gable projections and multipane stained-glass centre front window (Sec7/photo); front gablet and centre window added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
