---
nrhp_ref: '90000846'
nrhp_refs_all:
- '90000846'
name: Bates, John M. and Elizabeth, House No. 1
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1837 SW. Edgewood Rd.
gers_id: 17560731-add7-4d11-a335-ea128a54690b
status: finished
publishable: true
held_reason: null
lon: -122.69877931904763
lat: 45.504442023809524
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000846.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000846.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000846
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
source_script: pipeline/manual/90000846.py
model_file: models/oregon/multnomah/models-by-gers/17560731-add7-4d11-a335-ea128a54690b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69877931904763
  lat: 45.504442023809524
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000965cc5e2b7ac5ec0af1c6b9093c04640b386414fb9ac5ec038ec08f192c04640482f0f3eb9ac5ec0bb12dca392c04640b95a82e7b9ac5ec0cdf3966192c04640fa3207f7b9ac5ec0df8c9aaf92c04640ee98ba2bbbac5ec09109f83592c0464077ad73c2baac5ec0b62dca6c90c046400ce6af90b9ac5ec039680af890c046401219b1aab9ac5ec0b66f496991c046401e6b4606b9ac5ec0740af2b391c04640e397b0ecb8ac5ec02182604491c04640e9cab106b9ac5ec05006fd3b91c04640307a13e8b8ac5ec027a1f48590c0464060e7a6cdb8ac5ec0b65bdc9090c04640d1b99168b8ac5ec07b4963b48ec04640d2eddbffb6ac5ec0280351418fc046404fde115fb7ac5ec021544e2091c046404f99f628b7ac5ec0442a317491c0464049ab1045b7ac5ec08ca8e4f791c046407286e28eb7ac5ec07a99171692c04640965cc5e2b7ac5ec0af1c6b9093c04640
  bbox:
  - -122.698924
  - 45.504355
  - -122.6986694
  - 45.5045033
  index_anchor_offset_m: 3.23
---

# 90000846 — Bates, John M. and Elizabeth, House No. 1

1837 SW. Edgewood Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `17560731-add7-4d11-a335-ea128a54690b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000846.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Terraced siting/garage level not modelled
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000846 — Bates, John M. and Elizabeth, House No. 1 (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/90000846-Text.pdf`, `90000846-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Pipes design 2st over full basement terraced hillside, steep hip roof hidden gutter, dominant oversized brick chimney, stucco/rough cement wood frame, regular horizontal 4-light casements, west front rectangular 2st projecting bay recessed entry, east 3-sided bay, garage ell street level; photos stucco steep hip projecting bay casements

Model: bespoke `pipeline/manual/90000846.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 159 m2, GERS `17560731-add7-4d11-a335-ea128a54690b`).
Eave 6.2 m, total 9.4 m, roof `hip`, floors/opening rows 2,
front azimuth ~270deg. Features written in script: bay, chimney1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Terraced siting/garage level not modelled. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/90000846.py`; packet `models/oregon/by-gers/17560731-add7-4d11-a335-ea128a54690b/model.gltf` +
`metadata.json` (114578 bytes, sha256 272023ca69a0…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000846-Text.pdf`), nomination photos viewed (`90000846-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: dominant oversized brick chimney (Sec7/photo) was a normal chimney; oversized chimney mass added through steep hip roof. Regenerated bespoke script (no procedural generator), render3 saved: render3.
