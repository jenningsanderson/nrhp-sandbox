---
nrhp_ref: '88000080'
nrhp_refs_all:
- '88000080'
name: Bertram, Henry, Sr., House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 6160 SE Webfoot Rd.
gers_id: 95bf9b11-0c42-4a92-bd17-0e7a40c513c9
status: held
publishable: false
held_reason: 'footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches'
lon: -123.0860836
lat: 45.2141698
eave_height_m: 7.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000080
quality:
  verdict: held
  held_reason: 'footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus
    ell/porches'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-merged-or-wrong: 270m2/18.6x28.6m vs main
    volume 36x30ft (~100m2) plus ell/porches independentReview: twin polygonal bays narrowed, chimney
    total corrected, azimuth to north facade; held confirmed (270m2 vs 36x30ft main volume)'
sculpt: sculpt.py
source_script: pipeline/manual/88000080.py
model_file: models/oregon/yamhill/models-by-gers/95bf9b11-0c42-4a92-bd17-0e7a40c513c9.gltf
index: models/oregon/yamhill/index.yaml
---

# 88000080 — Bertram, Henry, Sr., House

6160 SE Webfoot Rd., Dayton, Yamhill County, Oregon.

Status **held** — held: footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches. GERS `95bf9b11-0c42-4a92-bd17-0e7a40c513c9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000080.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches

## Judge / review summary

Review verdicts: Verdict: Held — footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches independentReview: twin polygonal bays narrowed, chimney total corrected, azimuth to north facade; held confirmed (270m2 vs 36x30ft main volume)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000080 — Bertram, Henry, Sr., House (Dayton)**

Verdict: Held — footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne-Eastlake 2.5-story main 36x30ft, steep shingle hip lateral gables, symmetrical north facade twin polygonal bays fancywork central entry, rear ell/porches; footprint 270m2/19x29m merged beyond main+ell

Model: bespoke `pipeline/manual/88000080.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 270 m2, GERS `95bf9b11-0c42-4a92-bd17-0e7a40c513c9`).
Eave 7.0 m, total/ridge 10.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.2,w=3.2,h0=6.4,h=10.2); gablet(b,FRONT,t=0.8,w=3.2,h0=6.4,h=10.2); chimney_at(b,b.cx,b.cy-3,11.4). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/88000080.py`; packet `models/oregon/by-gers/95bf9b11-0c42-4a92-bd17-0e7a40c513c9/model.gltf` +
`metadata.json` (161210 bytes, sha256 24791cf743c0…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: twin polygonal bays narrowed, chimney total corrected, azimuth to north facade; held confirmed (270m2 vs 36x30ft main volume).

Render3: render3. Verdict: held. Held reason: footprint-merged-or-wrong: 270m2/18.6x28.6m vs main volume 36x30ft (~100m2) plus ell/porches.
