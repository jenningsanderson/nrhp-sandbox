---
nrhp_ref: '100002647'
nrhp_refs_all:
- '100002647'
name: Shute-Meierjurgen Farmstead
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 4825 NE Starr Blvd.
gers_id: 9c3c3833-ccae-4af2-af6d-0c66046ca048
status: finished
publishable: true
held_reason: null
lon: -122.9370234
lat: 45.5550714
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002647.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002647.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002647
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/100002647.py
model_file: models/oregon/washington/models-by-gers/9c3c3833-ccae-4af2-af6d-0c66046ca048.gltf
index: models/oregon/washington/index.yaml
---

# 100002647 — Shute-Meierjurgen Farmstead

4825 NE Starr Blvd., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `9c3c3833-ccae-4af2-af6d-0c66046ca048`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002647.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100002647 — Shute-Meierjurgen Farmstead (Hillsboro)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text PDF with embedded photos (Photos PDF not digitized/placeholder); Section 7 read and embedded photos viewed.

Evidence: Sec7: 2st Queen Anne-vernacular farmhouse cross-gable, double-drop weatherboard, shingle gables, full-width double porch columns/turned posts, north wing; embedded photos white house green gable (Photos PDF not digitized)

Model: bespoke `pipeline/manual/100002647.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 280 m2, GERS `9c3c3833-ccae-4af2-af6d-0c66046ca048`).
Eave 6.8 m, total 9.6 m, roof `gable`, floors/opening rows 2,
front azimuth ~180deg. Features written in script: porch2, gablets:1, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/100002647.py`; packet `models/oregon/by-gers/9c3c3833-ccae-4af2-af6d-0c66046ca048/model.gltf` +
`metadata.json` (114376 bytes, sha256 1dddeab6cc3b…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/100002647-Text.pdf`), embedded Text-PDF photos viewed (Photos PDF placeholder/not digitized), render2 compared with photo/text.
Largest discrepancy fix: full-width double porch read as slab with green balcony blocks; turned porch posts, upper balustrade and green shingle front gable added per Sec7/embedded photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
