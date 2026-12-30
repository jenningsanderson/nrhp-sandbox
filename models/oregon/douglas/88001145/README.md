---
nrhp_ref: '88001145'
nrhp_refs_all:
- '88001145'
name: Howell--Kohlhagen House
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 848 SE Jackson St.
gers_id: bce5ef12-c5c7-4421-9c6d-c2794e697314
status: finished
publishable: true
held_reason: null
lon: -123.34619518571428
lat: 43.20653024285714
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001145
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
source_script: pipeline/manual/88001145.py
model_file: models/oregon/douglas/models-by-gers/bce5ef12-c5c7-4421-9c6d-c2794e697314.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.34619518571428
  lat: 43.20653024285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000bbf083f329d65ec092280f666e9a45408dd7176426d65ec0dbe044f46b9a4540dbbfb2d224d65ec0e4349fce709a45408759c3a027d65ec0bf3edfbb729a45405cee827728d65ec0b5caa722709a4540df6dde3829d65ec0910832a7709a4540bbf083f329d65ec092280f666e9a4540
  bbox:
  - -123.3463105
  - 43.2064195
  - -123.3459975
  - 43.2066264
  index_anchor_offset_m: 3.0
---

# 88001145 — Howell--Kohlhagen House

848 SE Jackson St., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `bce5ef12-c5c7-4421-9c6d-c2794e697314`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001145.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001145 — Howell--Kohlhagen House (Roseburg)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/88001145-Text.pdf, 88001145-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st Gothic/Italianate drop siding, steep gable cross gable, east facade elongated wall dormers + 2st projection parlor bay, Tuscan porch/veranda, finials; photo steep gable bay porch

Model: bespoke `pipeline/manual/88001145.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 314 m2, GERS `bce5ef12-c5c7-4421-9c6d-c2794e697314`).
Eave 6.4 m, total 9.8 m, roof `gable`, floors/opening rows 2,
front azimuth ~115deg. Features written in script: porch, bay, dormers:2, crests, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/88001145.py`; packet `models/oregon/by-gers/bce5ef12-c5c7-4421-9c6d-c2794e697314/model.gltf` +
`metadata.json` (130676 bytes, sha256 d2d9bcc1af6d…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/88001145-Text.pdf`), nomination photos viewed (`88001145-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: floating front cresting and elongated wall dormers/parlor bay misread; cresting removed, elongated wall dormers and Tuscan veranda columns added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
