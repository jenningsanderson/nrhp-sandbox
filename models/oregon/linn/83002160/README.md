---
nrhp_ref: '83002160'
nrhp_refs_all:
- '83002160'
name: Cooley, George C., House
state: oregon
county: Linn
county_slug: linn
city: Brownsville
address: 220 Blakely Ave.
gers_id: 2752302a-aa5b-430b-b76d-d5e0bf3e874a
status: held
publishable: false
held_reason: Footprint 149m2 vs 20x42ft (78m2) house; merges sheds/additions, needs rematch
lon: -122.9828123
lat: 44.3849392
eave_height_m: 4.0
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002160
quality:
  verdict: held
  held_reason: Footprint 149m2 vs 20x42ft (78m2) house; merges sheds/additions, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 149m2 vs 20x42ft (78m2) house; merges sheds/additions,
    needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/83002160.py
model_file: models/oregon/linn/models-by-gers/2752302a-aa5b-430b-b76d-d5e0bf3e874a.gltf
index: models/oregon/linn/index.yaml
---

# 83002160 — Cooley, George C., House

220 Blakely Ave., Brownsville, Linn County, Oregon.

Status **held** — held: Footprint 149m2 vs 20x42ft (78m2) house; merges sheds/additions, needs rematch. GERS `2752302a-aa5b-430b-b76d-d5e0bf3e874a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002160.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 149m2 vs 20x42ft (78m2) house; merges sheds/additions, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 149m2 vs 20x42ft (78m2) house; merges sheds/additions, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002160 — Cooley, George C., House (Brownsville)**

Verdict: HELD — Footprint 149m2 vs 20x42ft (78m2) house; merges sheds/additions, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st gable box-construction house 20x42ft, full-length hip porch chamfered posts, weatherboard wood shingle roof; photo gable front porch

Model: bespoke `pipeline/manual/83002160.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 149 m2, GERS `2752302a-aa5b-430b-b76d-d5e0bf3e874a`).
Eave 4.0 m, total 7.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.5,w=2.8,h0=3.8,h=7.2); chimney_at(b,b.cx,b.cy-3,8.0)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/83002160.py`; packet `models/oregon/by-gers/2752302a-aa5b-430b-b76d-d5e0bf3e874a/model.gltf` +
`metadata.json` (61921 bytes, sha256 a3d689ffe6a5…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; invented dormer gablet removed (photo plain gable + full hip porch), azimuth 3/4. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
