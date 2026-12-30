---
nrhp_ref: '86001222'
nrhp_refs_all:
- '86001222'
name: Flavel, Captain George Conrad, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 627 Fifteenth St.
gers_id: ee5e33e8-65b7-46d4-a510-6c025559b732
status: finished
publishable: true
held_reason: null
lon: -123.8273915
lat: 46.1867736
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001222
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
source_script: pipeline/manual/86001222.py
model_file: models/oregon/clatsop/models-by-gers/ee5e33e8-65b7-46d4-a510-6c025559b732.gltf
index: models/oregon/clatsop/index.yaml
---

# 86001222 — Flavel, Captain George Conrad, House

627 Fifteenth St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `ee5e33e8-65b7-46d4-a510-6c025559b732`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001222.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86001222 — Flavel, Captain George Conrad, House (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/86001222-Text.pdf, 86001222-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2.5st Colonial Revival lap siding, intersecting flared hip, pedimented/hipped dormers, east front, stone foundation, 2 massive chimneys; photo hip house dormers porch

Model: bespoke `pipeline/manual/86001222.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 187 m2, GERS `ee5e33e8-65b7-46d4-a510-6c025559b732`).
Eave 7.6 m, total 10.6 m, roof `hip`, floors/opening rows 3,
front azimuth ~88deg. Features written in script: dormers:2, porch, stonebase, chimneys:2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/86001222.py`; packet `models/oregon/by-gers/ee5e33e8-65b7-46d4-a510-6c025559b732/model.gltf` +
`metadata.json` (140790 bytes, sha256 bbb2a8181a65…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/86001222-Text.pdf`), nomination photos viewed (`86001222-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: pedimented/hipped dormers were tiny and wrap porch/massive chimneys weak; larger hipped dormers, porch posts and massive chimney caps added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
