---
nrhp_ref: '80003361'
nrhp_refs_all:
- '80003361'
name: Cole, David, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1441 N. McClellan St.
gers_id: d1e8064d-5677-49a7-9302-1e8642741bbd
status: finished
publishable: true
held_reason: null
lon: -122.68233602105265
lat: 45.58336581578948
eave_height_m: 7.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003361.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003361.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003361
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003361.py
model_file: models/oregon/multnomah/models-by-gers/d1e8064d-5677-49a7-9302-1e8642741bbd.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68233602105265
  lat: 45.58336581578948
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000130000004a6650c8a9ab5ec03dafc277acca464014c6bbc8a9ab5ec078dbe09fadca464032f3d36eaaab5ec078dbe09fadca464032f3d36eaaab5ec059d6a2aaaeca464079b6a228abab5ec059d6a2aaaeca4640cc6c46bcabab5ec0c416cca9aeca464007b06df6acab5ec0c416cca9aeca46403c5002f6acab5ec01fc429ceacca4640cb38fc24adab5ec01fc429ceacca464001d99024adab5ec085d78926abca4640f52d73baacab5ec085d78926abca4640606e9cb9acab5ec0c185e1c8a8ca46404faa2281abab5ec05645b8c9a8ca46404faa2281abab5ec0f1513530a8ca4640bbede7b9aaab5ec0f1513530a8ca4640854d53baaaab5ec021bc2cdca8ca46408b3b399eaaab5ec021bc2cdca8ca4640559ba49eaaab5ec0a8efeb76acca46404a6650c8a9ab5ec03dafc277acca4640
  bbox:
  - -122.6824429
  - 45.5832577
  - -122.6822377
  - 45.5834554
  index_anchor_offset_m: 2.33
---

# 80003361 — Cole, David, House

1441 N. McClellan St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d1e8064d-5677-49a7-9302-1e8642741bbd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003361.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003361 — Cole, David, House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: c1890 Queen Anne 2.5st main 38x54ft + 3.5st utility, hipped cedar roof 3 gabled projections + octagonal corner tower, horizontal lower/shingle upper siding imbricated bands, N+E classically detailed open porch Tuscan columns pedimented gables, Palladian gable window; photo porch pediment + tower gable

Model: bespoke `pipeline/manual/80003361.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 244 m2, GERS `d1e8064d-5677-49a7-9302-1e8642741bbd`).
Eave 7.2 m, total 11.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
imbricated shingle band between stories; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003361.py`; packet `models/oregon/by-gers/d1e8064d-5677-49a7-9302-1e8642741bbd/model.gltf` +
`metadata.json` (141211 bytes, sha256 92cab3e37cb3…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/80003361-Text.pdf), nomination photos viewed (conflation/oregon/cache/80003361-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: octagonal tower raised/narrowed so body reads above eave, north porch widened, documented east porch added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
