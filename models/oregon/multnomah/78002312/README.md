---
nrhp_ref: '78002312'
nrhp_refs_all:
- '78002312'
name: Dosch, Henry E., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5298 SW Dosch Rd.
gers_id: b734988c-2a24-4513-bc8e-a20421e2eab4
status: finished
publishable: true
held_reason: null
lon: -122.70684384615384
lat: 45.48742218461538
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002312
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held independentReviewNote:
    same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/78002312.py
model_file: models/oregon/multnomah/models-by-gers/b734988c-2a24-4513-bc8e-a20421e2eab4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70684384615384
  lat: 45.48742218461538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000d0000003fe7c9903ead5ec0c2bdd7b562be4640e71a66683cad5ec099ba2bbb60be46404cfa7b293cad5ec033373a4261be4640417d70e33bad5ec00457790261be4640c4a6dfcf3aad5ec0e5efde5163be4640a6738fb63bad5ec06886432564be4640eeddd5613bad5ec0fc2b75da64be464034fdc8633cad5ec0f03504c765be4640e1b9522a3cad5ec06638544266be46405de96b4c3ead5ec07dfe203768be4640c2d952ac3fad5ec0d236fe4465be4640b7a79a0f3ead5ec09db3aaca63be46403fe7c9903ead5ec0c2bdd7b562be4640
  bbox:
  - -122.7070113
  - 45.487327
  - -122.7067146
  - 45.4875554
  index_anchor_offset_m: 2.27
---

# 78002312 — Dosch, Henry E., House

5298 SW Dosch Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b734988c-2a24-4513-bc8e-a20421e2eab4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002312.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- Main lobe + north wing in articulated polygon; address renumbered 4825 Dosch Park Ln
- Historic snapshot photos only

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002312 — Dosch, Henry E., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/78002312-Text.pdf, 78002312-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st Rural Vernacular, original 40x33ft + additions, main gable full length, south symmetrical facade central+2 wall dormers, flat full-width porch, balcony, shingle gables/dormers; photo house porch dormers

Model: bespoke `pipeline/manual/78002312.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 296 m2, GERS `b734988c-2a24-4513-bc8e-a20421e2eab4`).
Eave 6.0 m, total 8.8 m, roof `gable`, floors/opening rows 2,
front azimuth ~213deg. Features written in script: porch_wide, dormers:3, balconies, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/78002312.py`; packet `models/oregon/by-gers/b734988c-2a24-4513-bc8e-a20421e2eab4/model.gltf` +
`metadata.json` (150976 bytes, sha256 c3ff655a8d44…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/78002312-Text.pdf`), nomination photos viewed (`78002312-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: DEMOTED publishable->held: footprint 296m2/bbox 23x25m vs Sec7 original house 40x33ft=122m2 plus one-story wings; render2 is a long bar merging additions/secondary mass, needs rematch/splitting. Large central wall dormer with balcony door and flat full-width porch posts added per Sec7; held flag set. Regenerated bespoke script (no procedural generator), render3 saved: render3.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/78002312-*.pdf).

Evidence: Original 2st house 40x33ft wood frame brick foundation, main gable cedar, c1893 1st north wing + sunroom, full-width front porch flat roof chamfered posts, central entry vestibule; historic snapshot views
Decision: Match: Old b734988c place Henry E. Dosch House inside, contains 4825 SW Dosch Park Ln (renumbered from 5298 SW Dosch Rd), articulated diagonal 296m2 main+wings; delineated main lobe + wing low; neighbours Dosch Park Ln rejected
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.0} mean 3.2. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS b734988c-2a24-4513-bc8e-a20421e2eab4 models/oregon/multnomah/models-by-gers/b734988c-2a24-4513-bc8e-a20421e2eab4.gltf bytes=75765 sha256=c7ff6f631e3e6df37e0b36dce6bf2a4739b5c095f3ae6b32c002a1593b3ce529
Gaps: Main lobe + north wing in articulated polygon; address renumbered 4825 Dosch Park Ln; Historic snapshot photos only
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
