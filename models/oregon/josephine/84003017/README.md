---
nrhp_ref: '84003017'
nrhp_refs_all:
- '84003017'
name: Grant Pass City Hall and Fire Station
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 4th and H Sts.
gers_id: 148bed6d-e577-4e8a-b96a-d4730efa9948
status: held
publishable: false
held_reason: 'footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall'
lon: -123.3304508
lat: 42.439397
eave_height_m: 7.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003017
quality:
  verdict: held
  held_reason: 'footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft
    (~279m2) city hall independentReview: hose-tower total corrected, azimuth to porch front; held confirmed
    (1108m2 vs 50x60ft city hall)'
sculpt: sculpt.py
source_script: pipeline/manual/84003017.py
model_file: models/oregon/josephine/models-by-gers/148bed6d-e577-4e8a-b96a-d4730efa9948.gltf
index: models/oregon/josephine/index.yaml
---

# 84003017 — Grant Pass City Hall and Fire Station

4th and H Sts., Grants Pass, Josephine County, Oregon.

Status **held** — held: footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall. GERS `148bed6d-e577-4e8a-b96a-d4730efa9948`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003017.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall

## Judge / review summary

Review verdicts: Verdict: Held — footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall independentReview: hose-tower total corrected, azimuth to porch front; held confirmed (1108m2 vs 50x60ft city hall)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003017 — Grant Pass City Hall and Fire Station (Grants Pass)**

Verdict: Held — footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2-story white plastic-brick City Hall/Fire Station 50x60ft final design, classical entablature porch Doric columns, 6/1 sash, hose tower reduced 6ft above roof; footprint 1108m2/52x43m merged block

Model: bespoke `pipeline/manual/84003017.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 1108 m2, GERS `148bed6d-e577-4e8a-b96a-d4730efa9948`).
Eave 7.4 m, total/ridge 8.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
turret(b,b.cx+6,b.cy-4,r=1.8,h=10.0,spire=0.8,n=4). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84003017.py`; packet `models/oregon/by-gers/148bed6d-e577-4e8a-b96a-d4730efa9948/model.gltf` +
`metadata.json` (251987 bytes, sha256 4d707a321210…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: hose-tower total corrected, azimuth to porch front; held confirmed (1108m2 vs 50x60ft city hall).

Render3: render3. Verdict: held. Held reason: footprint-merged-or-wrong: 1108m2/52x43m vs 50x60ft (~279m2) city hall.
