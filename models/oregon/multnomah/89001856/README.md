---
nrhp_ref: '89001856'
nrhp_refs_all:
- '89001856'
name: Bader, Louis J., House and Garden
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3604 SE. Oak St.
gers_id: 4f24d282-644b-49c4-8c8b-5dc2965cdcb9
status: finished
publishable: true
held_reason: null
lon: -122.62707352857144
lat: 45.51998541428571
eave_height_m: 7.0
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001856.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001856.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001856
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
source_script: pipeline/manual/89001856.py
model_file: models/oregon/multnomah/models-by-gers/4f24d282-644b-49c4-8c8b-5dc2965cdcb9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62707352857144
  lat: 45.51998541428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000d63329aa23a85ec094d3e81f8ec24640424f143221a85ec0ab15b71b8ec24640d70eeb3221a85ec0c443183f8dc24640616b5b3920a85ec09ac46a3d8dc24640430d953520a85ec0bbd05ca791c246408335cea623a85ec0cd0d3cad91c24640d63329aa23a85ec094d3e81f8ec24640
  bbox:
  - -122.6271768
  - 45.5199353
  - -122.6269659
  - 45.5200707
  index_anchor_offset_m: 3.41
---

# 89001856 — Bader, Louis J., House and Garden

3604 SE. Oak St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `4f24d282-644b-49c4-8c8b-5dc2965cdcb9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001856.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Intersecting hip gables simplified
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001856 — Bader, Louis J., House and Garden (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/89001856-Text.pdf`, `89001856-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Tudor Revival 2.5st stucco decorative half-timbers, faces north Oak St, main wing 43.5x31ft+11ft west extension, rear SE wing, main roof hipped centred above entry porch, front gable NW elaborately half-timbered, massive brick chimney west above ridge; photos north front half-timber gable+chimney+hip roof

Model: bespoke `pipeline/manual/89001856.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 211 m2, GERS `4f24d282-644b-49c4-8c8b-5dc2965cdcb9`).
Eave 7.0 m, total 9.7 m, roof `hip`, floors/opening rows 2,
front azimuth ~0deg. Features written in script: halftimber, porch, dormer2, chimney1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Intersecting hip gables simplified. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89001856.py`; packet `models/oregon/by-gers/4f24d282-644b-49c4-8c8b-5dc2965cdcb9/model.gltf` +
`metadata.json` (129506 bytes, sha256 08fc67e27539…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89001856-Text.pdf`), nomination photos viewed (`89001856-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: elaborately half-timbered front gable at NW corner (Sec7/photo) was missing; gablet added at west end of north front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
