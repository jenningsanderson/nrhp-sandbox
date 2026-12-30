---
nrhp_ref: '81000709'
nrhp_refs_all:
- '81000709'
name: Rand, Ed, House
state: oregon
county: Baker
county_slug: baker
city: Baker
address: 1700 4th St.
gers_id: f835c8e7-3900-4770-bce4-1993d14acc43
status: finished
publishable: true
held_reason: null
lon: -117.83410312000001
lat: 44.77467868
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000709.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000709.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000709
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
source_script: pipeline/manual/81000709.py
model_file: models/oregon/baker/models-by-gers/f835c8e7-3900-4770-bce4-1993d14acc43.gltf
index: models/oregon/baker/index.yaml
anchor:
  lon: -117.83410312000001
  lat: 44.77467868
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000da4d959460755dc0d40d147827634640a5ad009560755dc020cdfd7a2a634640dfb941fe63755dc0f64d50792a634640145ad6fd63755dc0aa8e667627634640da4d959460755dc0d40d147827634640
  bbox:
  - -117.8342281
  - 44.7746418
  - -117.8340198
  - 44.7747339
  index_anchor_offset_m: 1.93
---

# 81000709 — Rand, Ed, House

1700 4th St., Baker, Baker County, Oregon.

Status **finished**. GERS `f835c8e7-3900-4770-bce4-1993d14acc43`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000709.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Stone texture flat colour; dormer scale simplified
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000709 — Rand, Ed, House (Baker)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/81000709-Text.pdf`, `81000709-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Craftsman/Queen Anne rectangular ~30x44ft oriented west 4th St, foundation+ground walls coursed rock-faced tuff stone, outsized gable dormers west/north pedimented cornices exposed purlins console brackets, south dormer pent eave, recessed front/rear porches under main roof stone corner post/railings, wood shingle roof; photos west/south stone ground steep roof big dormers

Model: bespoke `pipeline/manual/81000709.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 169 m2, GERS `f835c8e7-3900-4770-bce4-1993d14acc43`).
Eave 3.6 m, total 7.4 m, roof `gable_perp`, floors/opening rows 1,
front azimuth ~270deg. Features written in script: porch, dormer1, chimney1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Stone texture flat colour; dormer scale simplified. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/81000709.py`; packet `models/oregon/by-gers/f835c8e7-3900-4770-bce4-1993d14acc43/model.gltf` +
`metadata.json` (58219 bytes, sha256 bb7d476ec92a…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000709-Text.pdf`), nomination photos viewed (`81000709-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: ground-story walls are coursed rock-faced tuff stone and dormers are outsized (Sec7/photo); stone ground story and large front dormer added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
