---
nrhp_ref: '72001085'
nrhp_refs_all:
- '72001085'
name: Old Stone House
state: oregon
county: Malheur
county_slug: malheur
city: Vale
address: 283 S. Main St.
gers_id: c31cf395-c5e6-41b1-8f2a-30acd426d705
status: held
publishable: false
held_reason: Footprint 498m2 bbox21x30m vs 26x40ft stone house (97m2); merges adjacent mass, needs rematch;
  text-only
lon: -117.2398069
lat: 43.9807072
eave_height_m: 6.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001085
quality:
  verdict: held
  held_reason: Footprint 498m2 bbox21x30m vs 26x40ft stone house (97m2); merges adjacent mass, needs rematch;
    text-only
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint mismatch: Footprint 498m2 bbox21x30m vs 26x40ft
    stone house (97m2); merges adjacent mass, needs rematch; text-only'
sculpt: sculpt.py
source_script: pipeline/manual/72001085.py
model_file: models/oregon/malheur/models-by-gers/c31cf395-c5e6-41b1-8f2a-30acd426d705.gltf
index: models/oregon/malheur/index.yaml
---

# 72001085 — Old Stone House

283 S. Main St., Vale, Malheur County, Oregon.

Status **held** — held: Footprint 498m2 bbox21x30m vs 26x40ft stone house (97m2); merges adjacent mass, needs rematch; text-only. GERS `c31cf395-c5e6-41b1-8f2a-30acd426d705`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72001085.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- TEXT-ONLY: nomination photos PDF is 1-page placeholder, not digitized; form from Section 7 text only

## Judge / review summary

Review verdicts: Verdict: Held — footprint mismatch: Footprint 498m2 bbox21x30m vs 26x40ft stone house (97m2); merges adjacent mass, needs rematch; text-only

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**72001085 — Old Stone House (Vale)**

Verdict: Held — footprint mismatch: Footprint 498m2 bbox21x30m vs 26x40ft stone house (97m2); merges adjacent mass, needs rematch; text-only

Source: NPS nomination Text PDF only — Photos PDF is 1-page placeholder, not digitized (text-only).
Nomination Section 7 text read and photos viewed before sculpting (no photos digitized).

Evidence: 1872 Old Stone House 2-story sandstone 26x40ft rectangular, shallow hipped roof overhanging eaves, west tripartite facade 3 round-arch ground openings, flat-arch 2nd windows double-hung, covered outside stair north; TEXT-ONLY, photos PDF is 1-page placeholder not digitized

Model: bespoke `pipeline/manual/72001085.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 498 m2, GERS `c31cf395-c5e6-41b1-8f2a-30acd426d705`).
Eave 6.6 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: Footprint 498m2 bbox21x30m vs 26x40ft stone house (97m2); merges adjacent mass, needs rematch; text-only. Model exists but must be excluded from manifest pending rematch.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
arch openings underscaled; enlarged arch front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/72001085.py`; packet `models/oregon/by-gers/c31cf395-c5e6-41b1-8f2a-30acd426d705/model.gltf` +
`metadata.json` (165537 bytes, sha256 5e8cb784fbf5…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/72001085-Text.pdf), TEXT-ONLY (Photos PDF placeholder/not digitized, no photos viewed), render2 compared, render3 saved.
- Largest discrepancy fixed: text-only (photos placeholder labelled); azimuth to west tripartite facade, central round-arch opening reduced to Sec7 scale; held confirmed.
- Status after review: held — Footprint 498m2 bbox21x30m vs 26x40ft stone house (97m2); merges adjacent mass, needs rematch; text-only.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
