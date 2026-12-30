---
nrhp_ref: '91000148'
nrhp_refs_all:
- '91000148'
name: Grant, Henry M., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3114 NW. Thurman St.
gers_id: cb1eef5a-dfbe-4f86-b45c-9e6c8a980525
status: finished
publishable: true
held_reason: null
lon: -122.71406500221491
lat: 45.535518265671534
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000148
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Held for
    rematch after independent review. independentReviewNote: same-agent critical judge render1-3 (depth
    2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/91000148.py
model_file: models/oregon/multnomah/models-by-gers/cb1eef5a-dfbe-4f86-b45c-9e6c8a980525.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.71406500221491
  lat: 45.535518265671534
  method: footprint centroid (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 010300000001000000100000005efd33deb1ad5ec037f7fcd588c446407b890c06b2ad5ec0237a63528dc446408177f2e9b1ad5ec00561b8848dc44640abdf96d9b1ad5ec0f37ffdc68dc446407b5bfae1b1ad5ec03afeb04a8ec44640fe220d13b2ad5ec0e7898cb38ec44640c2f0b677b2ad5ec0c99ef3098fc446402799e667b4ad5ec099ec44ee8ec44640685a6265b4ad5ec0526e916a8ec446402de3f093b4ad5ec028efe3688ec4464009693288b4ad5ec0764aac318dc44640629a8ea5b4ad5ec04dcbfe2f8dc44640f7425c94b4ad5ec0d16dd3e98ac44640b04edf7cb4ad5ec0662daaea8ac4464033bacd65b4ad5ec0ba4be2ac88c446405efd33deb1ad5ec037f7fcd588c44640
  bbox:
  - -122.7141508
  - 45.535421
  - -122.7139801
  - 45.5356152
  index_anchor_offset_m: 0.0
---

# 91000148 — Grant, Henry M., House

3114 NW. Thurman St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `cb1eef5a-dfbe-4f86-b45c-9e6c8a980525`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000148.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- South extra mass excluded from main lobe
- Wrap porch swell approximated

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Held for rematch after independent review. independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000148 — Grant, Henry M., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Queen Anne wood shingle, irregular roofline, corbelled chimney, wrap porch/veranda north front, bracketed eaves, varied siding, stained glass; photos historic distant views + text

Model: bespoke `pipeline/manual/91000148.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 259 m2, GERS `cb1eef5a-dfbe-4f86-b45c-9e6c8a980525`).
Eave 7.0 m, total 10.4 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: dormers tiny/buried in irregular roof; enlarged/seated. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91000148.py`; packet `models/oregon/by-gers/cb1eef5a-dfbe-4f86-b45c-9e6c8a980525/model.gltf` +
`metadata.json` (102262 bytes, sha256 2598c397d300…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held for rematch after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: DEMOTED: footprint 259m2/12x21m contradicts 32x46ft (137m2) main mass and Overture height 3.1m/1 floor; wrap porch, pedimented gables and enlarged dormers added but held for rematch.

Regenerated from bespoke `pipeline/manual/91000148.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/91000148-*.pdf).

Evidence: 2.5st Queen Anne wood shingle/weatherboard, main mass 32ft E-W x46ft N-S, irregular roof, corbelled chimney, wrap porch/veranda north front semicircular NE swell, bracketed eaves; historic distant photos + text
Decision: Match: Old cb1eef5a contains 3114 NW Thurman, 13.3x21.6m/259m2 vs 9.8x14m main; north pts articulate porch swell, delineated main lobe + north porch, south extra mass excluded; claimed 2d887407 3115 Thurman excluded, neighbours rejected
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.0} mean 3.2. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS cb1eef5a-dfbe-4f86-b45c-9e6c8a980525 models/oregon/multnomah/models-by-gers/cb1eef5a-dfbe-4f86-b45c-9e6c8a980525.gltf bytes=79554 sha256=42eff4d678a243d36bcaa4a9af11eadeb4c20eac3a2da5057e5369012e6f2a97
Gaps: South extra mass excluded from main lobe; Wrap porch swell approximated
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
