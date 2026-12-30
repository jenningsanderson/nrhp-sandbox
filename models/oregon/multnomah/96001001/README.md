---
nrhp_ref: '96001001'
nrhp_refs_all:
- '96001001'
name: Northwestern National Bank Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 621 Morrison St., SW
gers_id: 6e625bf1-e917-4f3d-a263-506353b334ce
status: held
publishable: false
held_reason: Footprint 1445m2 bbox 66.4x43m vs nomination 60x200ft=1115m2 and 60ft (18.3m) deep; footprint
  depth >2x documented, merges rear block buildings, needs rematch/splitting (independent review demotion)
lon: -122.6790242
lat: 45.5193776
eave_height_m: 62.0
total_height_m: 65.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001001.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001001.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001001
quality:
  verdict: held
  held_reason: Footprint 1445m2 bbox 66.4x43m vs nomination 60x200ft=1115m2 and 60ft (18.3m) deep; footprint
    depth >2x documented, merges rear block buildings, needs rematch/splitting (independent review demotion)
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/96001001.py
model_file: models/oregon/multnomah/models-by-gers/6e625bf1-e917-4f3d-a263-506353b334ce.gltf
index: models/oregon/multnomah/index.yaml
---

# 96001001 — Northwestern National Bank Building

621 Morrison St., SW, Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 1445m2 bbox 66.4x43m vs nomination 60x200ft=1115m2 and 60ft (18.3m) deep; footprint depth >2x documented, merges rear block buildings, needs rematch/splitting (independent review demotion). GERS `6e625bf1-e917-4f3d-a263-506353b334ce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001001.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001001 — Northwestern National Bank Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/96001001-Text.pdf, 96001001-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 15st Classical bank tower 216ft, 200x60ft Morrison front, base/shaft/capital, giant pilasters Corinthian, stone; photo tall stone tower colonnade base

Model: bespoke `pipeline/manual/96001001.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 1445 m2, GERS `6e625bf1-e917-4f3d-a263-506353b334ce`).
Eave 62.0 m, total 65.8 m, roof `flat`, floors/opening rows 15,
front azimuth ~20deg. Features written in script: columns:8, cornice, bands.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/96001001.py`; packet `models/oregon/by-gers/6e625bf1-e917-4f3d-a263-506353b334ce/model.gltf` +
`metadata.json` (1658779 bytes, sha256 dfa886df5348…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/96001001-Text.pdf`), nomination photos viewed (`96001001-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: DEMOTED publishable->held: footprint 1445m2 bbox 66x43m vs Sec7 60x200ft=1115m2 (18.3m deep); depth more than double documented, merges rear block buildings, needs rematch/splitting. Giant Corinthian pilaster base, entablature and capital bands added per Sec7/photo; held flag set. Regenerated bespoke script (no procedural generator), render3 saved: render3.
