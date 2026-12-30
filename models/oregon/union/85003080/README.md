---
nrhp_ref: '85003080'
nrhp_refs_all:
- '85003080'
name: Foley Building
state: oregon
county: Union
county_slug: union
city: La Grande
address: 206 Chestnut St.
gers_id: 4b7901aa-cb39-4d7d-97c2-002fb74081e3
status: held
publishable: false
held_reason: Footprint 306m2 rectangle does not carry nomination U-plan light court or 5/3/2-story wing
  heights; partial wing mass needs rematch
lon: -118.095489
lat: 45.3296036
eave_height_m: 17.0
total_height_m: 18.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003080
quality:
  verdict: held
  held_reason: Footprint 306m2 rectangle does not carry nomination U-plan light court or 5/3/2-story wing
    heights; partial wing mass needs rematch
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/85003080.py
model_file: models/oregon/union/models-by-gers/4b7901aa-cb39-4d7d-97c2-002fb74081e3.gltf
index: models/oregon/union/index.yaml
---

# 85003080 — Foley Building

206 Chestnut St., La Grande, Union County, Oregon.

Status **held** — held: Footprint 306m2 rectangle does not carry nomination U-plan light court or 5/3/2-story wing heights; partial wing mass needs rematch. GERS `4b7901aa-cb39-4d7d-97c2-002fb74081e3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003080.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 306m2 rectangle does not carry nomination U-plan light court or 5/3/2-story wing heights; partial wing mass needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003080 — Foley Building (La Grande)**

Verdict: Held for rematch
Held reason: Footprint 306m2 rectangle does not carry nomination U-plan light court or 5/3/2-story wing heights; partial wing mass needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Foley Building white-brick Renaissance Commercial, U-plan light court, 5st south / 3st west / 2st east wings, rusticated base, elliptical-arch paired windows, cornice; photo south facade

Model: bespoke `pipeline/manual/85003080.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 306 m2, GERS `4b7901aa-cb39-4d7d-97c2-002fb74081e3`).
Eave 17.0 m, total 18.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arched windows/bands added; U-plan held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/85003080.py`; packet `models/oregon/by-gers/4b7901aa-cb39-4d7d-97c2-002fb74081e3/model.gltf` +
`metadata.json` (377484 bytes, sha256 6d7f348b2787…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/85003080-Text.pdf`), nomination photos viewed (`85003080-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; floating awning + oversize arch removed, elliptical storefront arch + cornice band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 306m2 rectangle does not carry nomination U-plan light court or 5/3/2-story wing heights; partial wing mass needs rematch
