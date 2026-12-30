---
nrhp_ref: '92001307'
nrhp_refs_all:
- '92001307'
name: Hub Department Store Building
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 125 Central Ave.
gers_id: a3e1f7f7-4a8e-4b4c-b820-f81673c6be59
status: held
publishable: false
held_reason: Footprint 930m2 30x31m merges Irving/Chandler/Jones blocks and rooftop house into one mass;
  nomination blocks are separate 50x100ft volumes, needs rematch/split
lon: -124.2138349
lat: 43.3677228
eave_height_m: 8.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001307
quality:
  verdict: held
  held_reason: Footprint 930m2 30x31m merges Irving/Chandler/Jones blocks and rooftop house into one mass;
    nomination blocks are separate 50x100ft volumes, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/92001307.py
model_file: models/oregon/coos/models-by-gers/a3e1f7f7-4a8e-4b4c-b820-f81673c6be59.gltf
index: models/oregon/coos/index.yaml
---

# 92001307 — Hub Department Store Building

125 Central Ave., Coos Bay, Coos County, Oregon.

Status **held** — held: Footprint 930m2 30x31m merges Irving/Chandler/Jones blocks and rooftop house into one mass; nomination blocks are separate 50x100ft volumes, needs rematch/split. GERS `a3e1f7f7-4a8e-4b4c-b820-f81673c6be59`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001307.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 930m2 30x31m merges Irving/Chandler/Jones blocks and rooftop house into one mass; nomination blocks are separate 50x100ft volumes, needs rematch/split

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001307 — Hub Department Store Building (Coos Bay)**

Verdict: Held for rematch
Held reason: Footprint 930m2 30x31m merges Irving/Chandler/Jones blocks and rooftop house into one mass; nomination blocks are separate 50x100ft volumes, needs rematch/split

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st brick/stucco Moderne/Mediterranean Hub/Irving Block, terra-cotta base, belt course, 1934 rooftop residence, later Chandler/Jones expansions; photo corner storefronts

Model: bespoke `pipeline/manual/92001307.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 930 m2, GERS `a3e1f7f7-4a8e-4b4c-b820-f81673c6be59`).
Eave 8.0 m, total 10.5 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
storefront band added; merged-block held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/92001307.py`; packet `models/oregon/by-gers/a3e1f7f7-4a8e-4b4c-b820-f81673c6be59/model.gltf` +
`metadata.json` (183376 bytes, sha256 35f6b3dbe168…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92001307-Text.pdf`), nomination photos viewed (`92001307-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; glass monitor replaced by 1934 rooftop residence volume, floating awning removed, storefront band on front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 930m2 30x31m merges Irving/Chandler/Jones blocks and rooftop house into one mass; nomination blocks are separate 50x100ft volumes, needs rematch/split
