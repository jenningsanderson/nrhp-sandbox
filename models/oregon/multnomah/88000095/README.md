---
nrhp_ref: '88000095'
nrhp_refs_all:
- '88000095'
name: Otis Elevator Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 230 NW Tenth Ave.
gers_id: c0ee7401-febc-4137-be90-b2055dfd370b
status: held
publishable: false
held_reason: Footprint 334m2 23x15m vs nomination 50x100ft site/building (465m2); east operations block
  truncated, needs rematch
lon: -122.6808257
lat: 45.5249776
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000095
quality:
  verdict: held
  held_reason: Footprint 334m2 23x15m vs nomination 50x100ft site/building (465m2); east operations block
    truncated, needs rematch
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/88000095.py
model_file: models/oregon/multnomah/models-by-gers/c0ee7401-febc-4137-be90-b2055dfd370b.gltf
index: models/oregon/multnomah/index.yaml
---

# 88000095 — Otis Elevator Company Building

230 NW Tenth Ave., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 334m2 23x15m vs nomination 50x100ft site/building (465m2); east operations block truncated, needs rematch. GERS `c0ee7401-febc-4137-be90-b2055dfd370b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000095.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 334m2 23x15m vs nomination 50x100ft site/building (465m2); east operations block truncated, needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000095 — Otis Elevator Company Building (Portland)**

Verdict: Held for rematch
Held reason: Footprint 334m2 23x15m vs nomination 50x100ft site/building (465m2); east operations block truncated, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1st Italian Renaissance Otis building, 50ft west facade 5 bays Flemish brick/terra cotta, red tile hip main block, flat clerestory east block, arched windows/entry; photo S/W

Model: bespoke `pipeline/manual/88000095.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 334 m2, GERS `c0ee7401-febc-4137-be90-b2055dfd370b`).
Eave 5.2 m, total 7.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
tile hip/arch entry strengthened; truncated held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/88000095.py`; packet `models/oregon/by-gers/c0ee7401-febc-4137-be90-b2055dfd370b/model.gltf` +
`metadata.json` (67899 bytes, sha256 6c6ff5d55135…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/88000095-Text.pdf`), nomination photos viewed (`88000095-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; entry arch reduced, clerestory monitor raised/glazed band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 334m2 23x15m vs nomination 50x100ft site/building (465m2); east operations block truncated, needs rematch
