---
nrhp_ref: '87001496'
nrhp_refs_all:
- '87001496'
name: Schnabel, Charles J. and Elsa, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2375 S.W. Park Pl.
gers_id: 8a5526fb-ee08-46ef-a641-64aeb65d4cd8
status: finished
publishable: true
held_reason: null
lon: -122.6997783
lat: 45.5215085
eave_height_m: 7.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001496.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001496.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001496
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
source_script: pipeline/manual/87001496.py
model_file: models/oregon/multnomah/models-by-gers/8a5526fb-ee08-46ef-a641-64aeb65d4cd8.gltf
index: models/oregon/multnomah/index.yaml
---

# 87001496 — Schnabel, Charles J. and Elsa, House

2375 S.W. Park Pl., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8a5526fb-ee08-46ef-a641-64aeb65d4cd8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001496.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Dormer scale simplified
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001496 — Schnabel, Charles J. and Elsa, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/87001496-Text.pdf`, `87001496-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Arts&Crafts 2.5st 4500sqft faces south SW Park Place, steep 45deg roof faces north/south, shed dormers front/rear enormous 2nd dormer 3 windows, red brick veneer basement, beveled wood shingles upper, stucco half-timber peaks/dormers, enclosed front porch multi-pane + front bay, 8-over-1 sash; photos south front twin gables/dormers shingles awnings

Model: bespoke `pipeline/manual/87001496.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 273 m2, GERS `8a5526fb-ee08-46ef-a641-64aeb65d4cd8`).
Eave 7.2 m, total 11.4 m, roof `gable_par`, floors/opening rows 2,
front azimuth ~180deg. Features written in script: dormer2, halftimber, porch, bay, chimney2, awning.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Dormer scale simplified. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/87001496.py`; packet `models/oregon/by-gers/8a5526fb-ee08-46ef-a641-64aeb65d4cd8/model.gltf` +
`metadata.json` (153708 bytes, sha256 1fb7cb9fa700…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87001496-Text.pdf`), nomination photos viewed (`87001496-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: enormous shed dormer with three windows on front slope (Sec7/photo) was two small dormers; wide shed dormer added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
