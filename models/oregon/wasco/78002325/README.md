---
nrhp_ref: '78002325'
nrhp_refs_all:
- '78002325'
name: Dalles Carnegie Library
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: E. 4th and Washington Sts.
gers_id: 2cfb2087-5a56-44d4-88d7-7c160ef0d214
status: held
publishable: false
held_reason: 'footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small
  pavilion'
lon: -121.1838561
lat: 45.6001955
eave_height_m: 5.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002325
quality:
  verdict: held
  held_reason: 'footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small
    pavilion'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus
    small pavilion'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-merged-or-wrong: 307m2 with 23.3m edges vs
    library 50x36ft (~167m2) plus small pavilion independentReview: flue total corrected, azimuth to temple-front
    pavilion; held confirmed (307m2 vs 50x36ft library)'
sculpt: sculpt.py
source_script: pipeline/manual/78002325.py
model_file: models/oregon/wasco/models-by-gers/2cfb2087-5a56-44d4-88d7-7c160ef0d214.gltf
index: models/oregon/wasco/index.yaml
---

# 78002325 — Dalles Carnegie Library

E. 4th and Washington Sts., The Dalles, Wasco County, Oregon.

Status **held** — held: footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small pavilion. GERS `2cfb2087-5a56-44d4-88d7-7c160ef0d214`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002325.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small pavilion

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small pavilion

## Judge / review summary

Review verdicts: Verdict: Held — footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small pavilion independentReview: flue total corrected, azimuth to temple-front pavilion; held confirmed (307m2 vs 50x36ft library)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002325 — Dalles Carnegie Library (The Dalles)**

Verdict: Held — footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small pavilion

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1-story on high basement Beaux-Arts brick library 50x36ft +6x16ft temple-front entrance pavilion north, paired windows, concrete bond beam, tall brick flues both sides; footprint 307m2/27x24m ~1.8x stated plan

Model: bespoke `pipeline/manual/78002325.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 307 m2, GERS `2cfb2087-5a56-44d4-88d7-7c160ef0d214`).
Eave 5.6 m, total/ridge 8.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
chimney_at(b,b.cx-7,b.cy,9.0,s=0.8); chimney_at(b,b.cx+7,b.cy,9.0,s=0.8). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/78002325.py`; packet `models/oregon/by-gers/2cfb2087-5a56-44d4-88d7-7c160ef0d214/model.gltf` +
`metadata.json` (226406 bytes, sha256 65e40adc4846…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: flue total corrected, azimuth to temple-front pavilion; held confirmed (307m2 vs 50x36ft library).

Render3: render3. Verdict: held. Held reason: footprint-merged-or-wrong: 307m2 with 23.3m edges vs library 50x36ft (~167m2) plus small pavilion.
