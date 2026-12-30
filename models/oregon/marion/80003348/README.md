---
nrhp_ref: '80003348'
nrhp_refs_all:
- '80003348'
name: Adolph Block
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 360--372 State St.
gers_id: 5b63e470-db3e-4429-83b7-1eeeafd37003
status: held
publishable: false
held_reason: Footprint is 42x7m strip (301m2) vs nomination 75x80ft rectangular block; partial strip/merged
  party-wall mass needs rematch
lon: -123.0394679
lat: 44.9398071
eave_height_m: 8.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003348
quality:
  verdict: held
  held_reason: Footprint is 42x7m strip (301m2) vs nomination 75x80ft rectangular block; partial strip/merged
    party-wall mass needs rematch
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/80003348.py
model_file: models/oregon/marion/models-by-gers/5b63e470-db3e-4429-83b7-1eeeafd37003.gltf
index: models/oregon/marion/index.yaml
---

# 80003348 — Adolph Block

360--372 State St., Salem, Marion County, Oregon.

Status **held** — held: Footprint is 42x7m strip (301m2) vs nomination 75x80ft rectangular block; partial strip/merged party-wall mass needs rematch. GERS `5b63e470-db3e-4429-83b7-1eeeafd37003`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003348.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint is 42x7m strip (301m2) vs nomination 75x80ft rectangular block; partial strip/merged party-wall mass needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003348 — Adolph Block (Salem)**

Verdict: Held for rematch
Held reason: Footprint is 42x7m strip (301m2) vs nomination 75x80ft rectangular block; partial strip/merged party-wall mass needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st High Victorian Italianate Adolph Block 75x80ft, 3 stores + stair bay, cast-iron shopfronts, segmental/round-arch 2nd windows, bracketed cornice, pedimented crest ball finials; historic north front

Model: bespoke `pipeline/manual/80003348.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 301 m2, GERS `5b63e470-db3e-4429-83b7-1eeeafd37003`).
Eave 8.6 m, total 10.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arched upper windows/crest added; strip held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003348.py`; packet `models/oregon/by-gers/5b63e470-db3e-4429-83b7-1eeeafd37003/model.gltf` +
`metadata.json` (141164 bytes, sha256 fa3484866a30…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003348-Text.pdf`), nomination photos viewed (`80003348-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; floating awning removed, arch reduced, crest ball finials. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint is 42x7m strip (301m2) vs nomination 75x80ft rectangular block; partial strip/merged party-wall mass needs rematch
