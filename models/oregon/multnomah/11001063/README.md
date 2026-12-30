---
nrhp_ref: '11001063'
nrhp_refs_all:
- '11001063'
name: Brick House Beautiful
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4005 NE Davis St.
gers_id: f6d810e6-7445-4792-a9a2-364617b15866
status: held
publishable: false
held_reason: Footprint 220m2 bbox13x24m vs 1599sqft house including attic/basement; merges converted garage/additions,
  needs rematch
lon: -122.6219774
lat: 45.5251786
eave_height_m: 5.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11001063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11001063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11001063
quality:
  verdict: held
  held_reason: Footprint 220m2 bbox13x24m vs 1599sqft house including attic/basement; merges converted
    garage/additions, needs rematch
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/11001063.py
model_file: models/oregon/multnomah/models-by-gers/f6d810e6-7445-4792-a9a2-364617b15866.gltf
index: models/oregon/multnomah/index.yaml
---

# 11001063 — Brick House Beautiful

4005 NE Davis St., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 220m2 bbox13x24m vs 1599sqft house including attic/basement; merges converted garage/additions, needs rematch. GERS `f6d810e6-7445-4792-a9a2-364617b15866`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11001063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 220m2 bbox13x24m vs 1599sqft house including attic/basement; merges converted garage/additions, needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11001063 — Brick House Beautiful (Portland)**

Verdict: Held for rematch
Held reason: Footprint 220m2 bbox13x24m vs 1599sqft house including attic/basement; merges converted garage/additions, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Exterior photo embedded in Text PDF (Photos PDF placeholder); viewed embedded photo.

Evidence: 1.5st English Cottage Brick House Beautiful, asymmetrical multi-gable steep roof, brick walls half-timber, stucco/shingle dormers, prominent chimney, central entry; embedded 1923 newspaper exterior photo

Model: bespoke `pipeline/manual/11001063.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 220 m2, GERS `f6d810e6-7445-4792-a9a2-364617b15866`).
Eave 5.4 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
steep gablet/dormer/chimney added; oversize held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/11001063.py`; packet `models/oregon/by-gers/f6d810e6-7445-4792-a9a2-364617b15866/model.gltf` +
`metadata.json` (124863 bytes, sha256 7373377c4783…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/11001063-Text.pdf`), nomination photos viewed (`11001063-Photos.pdf`, embedded exterior photos in the Text PDF), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; oversize arch removed, dormers outside footprint removed/replaced on front slope, prominent chimney enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 220m2 bbox13x24m vs 1599sqft house including attic/basement; merges converted garage/additions, needs rematch
