---
nrhp_ref: 00000803
nrhp_refs_all:
- 00000803
name: Parrish, William Albert and Anna May Bristow, Farmstead
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 30280 NE Wilsonville Rd.
gers_id: eca8ea04-12f5-4105-8561-df45f888f5ba
status: held
publishable: false
held_reason: 'footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only'
lon: -122.926699
lat: 45.2881051
eave_height_m: 6.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000803.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000803.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000803
quality:
  verdict: held
  held_reason: 'footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only'
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale
    only'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft
    (~169m2); woodshed-scale only independentReview: azimuth to front; held confirmed (25m2 fragment vs
    35x52ft farmhouse)'
sculpt: sculpt.py
source_script: pipeline/manual/00000803.py
model_file: models/oregon/yamhill/models-by-gers/eca8ea04-12f5-4105-8561-df45f888f5ba.gltf
index: models/oregon/yamhill/index.yaml
---

# 00000803 — Parrish, William Albert and Anna May Bristow, Farmstead

30280 NE Wilsonville Rd., Newberg, Yamhill County, Oregon.

Status **held** — held: footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only. GERS `eca8ea04-12f5-4105-8561-df45f888f5ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000803.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only

## Judge / review summary

Review verdicts: Verdict: Held — footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only independentReview: azimuth to front; held confirmed (25m2 fragment vs 35x52ft farmhouse)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000803 — Parrish, William Albert and Anna May Bristow, Farmstead (Newberg)**

Verdict: Held — footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2-story vernacular Queen Anne farmhouse 35x52ft, steep front gable, wrap porch turned posts, cedar lap siding; footprint 25m2 is woodshed-scale fragment (woodshed 15x19ft)

Model: bespoke `pipeline/manual/00000803.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 25 m2, GERS `eca8ea04-12f5-4105-8561-df45f888f5ba`).
Eave 6.2 m, total/ridge 9.5 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=2.6,h0=5.8,h=9.7); chimney_at(b,b.cx,b.cy,10.0). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/00000803.py`; packet `models/oregon/by-gers/eca8ea04-12f5-4105-8561-df45f888f5ba/model.gltf` +
`metadata.json` (57390 bytes, sha256 8e6306c3f79b…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: azimuth to front; held confirmed (25m2 fragment vs 35x52ft farmhouse).

Render3: render3. Verdict: held. Held reason: footprint-fragment: 25m2/4.6x5.7m vs farmhouse 35x52ft (~169m2); woodshed-scale only.
