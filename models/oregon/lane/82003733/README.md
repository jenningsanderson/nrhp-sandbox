---
nrhp_ref: '82003733'
nrhp_refs_all:
- '82003733'
name: McDonald Theater Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1004-1044 Willamette St.
gers_id: 7ba6ea0d-d115-4a24-95fb-861e22b59fe9
status: finished
publishable: true
held_reason: null
lon: -123.09327281666667
lat: 44.04845361666667
eave_height_m: 7.15
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003733.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003733.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003733
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'footprint 47.9x49.0m vs nomination 160x130ft (48.8x39.6m): front matches, depth
    ~8m oversize westward'
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable (footprint mismatch flagged, not held). | Verdict:
    **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003733.py
model_file: models/oregon/lane/models-by-gers/7ba6ea0d-d115-4a24-95fb-861e22b59fe9.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09327281666667
  lat: 44.04845361666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000b5a272b8fbc55ec06af6402b30064640dfb42ad3f9c55ec0596375502e0646401357df0af2c55ec00c6a09432e064640319e9cfcf1c55ec058eab4c93c06464014d9bdcbfbc55ec0d539abaa3c064640b5a272b8fbc55ec06af6402b30064640
  bbox:
  - -123.0934934
  - 44.0482868
  - -123.0928947
  - 44.0487301
  index_anchor_offset_m: 11.07
---

# 82003733 — McDonald Theater Building

1004-1044 Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `7ba6ea0d-d115-4a24-95fb-861e22b59fe9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003733.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 47.9x49.0m vs nomination 160x130ft (48.8x39.6m): front matches, depth ~8m oversize westward

## Gaps

- Footprint depth 47.9m vs text 130ft/39.6m (front 49.0m matches 160ft): rooted as-is, mismatch flagged; west portion may include later/adjacent mass
- Sign lettering, lion-head and egg-dart detail simplified; marquee is 1938-type form, not 1925 copper original
- Render1 viewed: front foreshortened/roof-dominated at AZ125, awnings read as fins - AZ38 frontal, tile/awning softened for render2

## Judge / review summary

Review verdicts: Verdict: publishable (footprint mismatch flagged, not held). | Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003733 McDonald Theater Building, Eugene — manual review**

Verdict: publishable (footprint mismatch flagged, not held).
Sources: nomination Text read (Section 7), Photos viewed (c.1927–42, 1981) from cache PDFs.
Evidence: 1925, 1-story 160×130 ft block, SW corner 10th & Willamette; Willamette facade + 1 bay on 10th cream terra cotta, 8 bays, pilasters/grey marble bases, display windows + tripartite transoms, black marble panels, dentil frieze, lion-head cornice, false shed tile parapet over flat roof, urn corner piers, blue medallions, marquee/arch/blade sign; rest unadorned concrete. Photos: awnings, marquee near north end, plain side walls.
Footprint: E front 49.0 m ≈ 160 ft ✓; depth 47.9 m vs text 130 ft/39.6 m — oversize westward, rooted as-is, mismatch in metadata. Overture height 7.16 = parapet; urns 8.55, blade 11.45.
Iterations: render1 front foreshortened/roof-dominated, awnings fin-like → AZ38 frontal, tile/awning softened. Render2: 8-bay terra-cotta front, marquee/blade, plain block read correctly.
Gaps: sign lettering, lion/egg-dart detail simplified; marquee 1938-type not 1925 copper; west mass may include adjacent/later volume — independent review to confirm publish vs hold on depth.

### Independent review — iteration 3
Reviewer did not sculpt this model. Sources: cache Text read (Section 7), cache Photos viewed (pages 1-13 odd), render2 viewed; fixed largest discrepancies in `pipeline/manual/82003733.py`, reran with argument `3`, viewed render3.
Verdict: **publishable**.
Fixes: Lightened flat roof, terracotta parapet tile band proud of cornice on Willamette + 10th return, pale awnings, thinner marquee canopy/fascia and narrower blade sign (photos 1/7/13).
Remaining: Footprint depth 47.9m vs text 130ft/39.6m remains flagged mismatch (front 49.0m matches 160ft, exact address/point inside): publishable, not held; west mass may include later/adjacent volume. Sign lettering/lion-head detail simplified.
Renders: render1, render2, render3.
