---
nrhp_ref: '82003726'
nrhp_refs_all:
- '82003726'
name: Fredenburg, Andrew J., House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 234 S. Holly St.
gers_id: f38c370d-749d-4c21-b946-efa0dceef658
status: held
publishable: false
held_reason: Footprint 218m2 bbox23x20m vs 32x18ft (53m2) main volume+stem; merges rear garage/additions,
  needs rematch
lon: -122.8738555
lat: 42.3227408
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003726
quality:
  verdict: held
  held_reason: Footprint 218m2 bbox23x20m vs 32x18ft (53m2) main volume+stem; merges rear garage/additions,
    needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 218m2 bbox23x20m vs 32x18ft (53m2) main volume+stem;
    merges rear garage/additions, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/82003726.py
model_file: models/oregon/jackson/models-by-gers/f38c370d-749d-4c21-b946-efa0dceef658.gltf
index: models/oregon/jackson/index.yaml
---

# 82003726 — Fredenburg, Andrew J., House

234 S. Holly St., Medford, Jackson County, Oregon.

Status **held** — held: Footprint 218m2 bbox23x20m vs 32x18ft (53m2) main volume+stem; merges rear garage/additions, needs rematch. GERS `f38c370d-749d-4c21-b946-efa0dceef658`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003726.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 218m2 bbox23x20m vs 32x18ft (53m2) main volume+stem; merges rear garage/additions, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 218m2 bbox23x20m vs 32x18ft (53m2) main volume+stem; merges rear garage/additions, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003726 — Fredenburg, Andrew J., House (Medford)**

Verdict: HELD — Footprint 218m2 bbox23x20m vs 32x18ft (53m2) main volume+stem; merges rear garage/additions, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st vernacular brick farmhouse 32x18ft main volume, gable/double-pitched roof, segmental-arch 1/1 sash, 2 interior brick chimneys, shed porch on stem; photo brick gable front

Model: bespoke `pipeline/manual/82003726.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 218 m2, GERS `f38c370d-749d-4c21-b946-efa0dceef658`).
Eave 6.0 m, total 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (porch_cols(b,FRONT,width_frac=0.6,h=2.6,depth=1.7,ncols=3)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/82003726.py`; packet `models/oregon/by-gers/f38c370d-749d-4c21-b946-efa0dceef658/model.gltf` +
`metadata.json` (195168 bytes, sha256 8de1ed51c7b2…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; porch narrowed, azimuth to principal front. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
