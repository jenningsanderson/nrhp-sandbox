---
nrhp_ref: '90001519'
nrhp_refs_all:
- '90001519'
name: Taylor, Fred E., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2873 NW Shenandoah Ter.
gers_id: b8ba2099-fdbc-4606-ac7a-1d1906d61575
status: finished
publishable: true
held_reason: null
lon: -122.710023488
lat: 45.531051288
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001519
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
source_script: pipeline/manual/90001519.py
model_file: models/oregon/multnomah/models-by-gers/b8ba2099-fdbc-4606-ac7a-1d1906d61575.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.710023488
  lat: 45.531051288
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000019000000f437fcc973ad5ec0d8a66730fcc346401efcc40174ad5ec0fc4e3860fcc3464018c627ae74ad5ec01a9c2dc5fac3464030c3da7374ad5ec0bb37d08dfac3464059ccbee174ad5ec09276a38ff9c3464014b93bc670ad5ec0351eb63ef6c34640430fc69970ad5ec0b125f5aff6c34640d85b6f4070ad5ec04c8e965ef6c346407f130a1170ad5ec02ea3fdb4f6c346409dd090966fad5ec07c123356f6c34640030f67d96ead5ec05dc53df1f7c34640d45f54f76dad5ec070eeaf1ef7c34640218a6e626dad5ec05173a895f8c346403f41bd746ead5ec0ce6042bbf9c34640c8c8a3656ead5ec0f73b1405fac34640920e6a1a6fad5ec07a765490fac34640d3e6ee296fad5ec0b0d1cd59fac34640d34213726fad5ec0f7f35c95fac34640fc6200f26fad5ec0bc992c49f9c34640433dd8bd70ad5ec033f8a00cfac346409cb34f1171ad5ec0699bd145f9c3464013ca0c6572ad5ec01b12f758fac346406c71321672ad5ec0df3bc505fbc34640719efbbc73ad5ec07fd12f5bfcc34640f437fcc973ad5ec0d8a66730fcc34640
  bbox:
  - -122.7102589
  - 45.5309523
  - -122.7098013
  - 45.5311394
  index_anchor_offset_m: 9.32
---

# 90001519 — Taylor, Fred E., House

2873 NW Shenandoah Ter., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b8ba2099-fdbc-4606-ac7a-1d1906d61575`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001519.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001519 — Taylor, Fred E., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/90001519-Text.pdf`, `90001519-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1918 Arts/English Cottage 2.5st stucco half-timber shingles irregular plan, hip+clipped gable south front, 5-sided bay north oriel east, exterior chimney east; photo stucco hip/gable

Model: bespoke `pipeline/manual/90001519.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 343 m2, GERS `b8ba2099-fdbc-4606-ac7a-1d1906d61575`).
Eave 6.8 m, total 10.4 m, roof `hip`, floors/opening rows 3.
Features written in script: halftimber, chim, bay, gablet.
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

Files: script `pipeline/manual/90001519.py`; packet `models/oregon/by-gers/b8ba2099-fdbc-4606-ac7a-1d1906d61575/model.gltf` +
`metadata.json` (253846 bytes, sha256 bca6a940596c…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90001519-Text.pdf`), nomination photos viewed (`90001519-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 sprawling low mass with 3 rows hid steep hip/clipped-gable south front and exterior chimney; opening rows corrected to 2, half-timber band removed from stucco front (half-timber is gable/upper detail), gablet shrunk, azimuth to south front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
