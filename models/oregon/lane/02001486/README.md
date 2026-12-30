---
nrhp_ref: 02001486
nrhp_refs_all:
- 02001486
name: Log Cabin Inn Ensemble
state: oregon
county: Lane
county_slug: lane
city: McKenzie Bridge
address: 56483 McKenzie Hiqhway
gers_id: 39b75427-6b7f-4717-856c-6d4a12389578
status: held
publishable: false
held_reason: Footprint 97m2 too small for 19-room 2st inn+ell; likely a cabin resource/wrong resource,
  needs rematch
lon: -122.1603114
lat: 44.1744367
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001486.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001486.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001486
quality:
  verdict: held
  held_reason: Footprint 97m2 too small for 19-room 2st inn+ell; likely a cabin resource/wrong resource,
    needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-undersize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 97m2 too small for 19-room 2st inn+ell; likely
    a cabin resource/wrong resource, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/02001486.py
model_file: models/oregon/lane/models-by-gers/39b75427-6b7f-4717-856c-6d4a12389578.gltf
index: models/oregon/lane/index.yaml
---

# 02001486 — Log Cabin Inn Ensemble

56483 McKenzie Hiqhway, McKenzie Bridge, Lane County, Oregon.

Status **held** — held: Footprint 97m2 too small for 19-room 2st inn+ell; likely a cabin resource/wrong resource, needs rematch. GERS `39b75427-6b7f-4717-856c-6d4a12389578`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02001486.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-undersize

## Gaps

- Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W
- HELD: Footprint 97m2 too small for 19-room 2st inn+ell; likely a cabin resource/wrong resource, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 97m2 too small for 19-room 2st inn+ell; likely a cabin resource/wrong resource, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02001486 — Log Cabin Inn Ensemble (McKenzie Bridge)**

Verdict: HELD — Footprint 97m2 too small for 19-room 2st inn+ell; likely a cabin resource/wrong resource, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/02001486-Text.pdf, 02001486-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: Log Cabin Inn 2st gable dormers, log walls, 5-bay front, 1st ell, Rustic ensemble 9 resources; photo distant inn sign/buildings

Model: bespoke `pipeline/manual/02001486.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 97 m2, GERS `39b75427-6b7f-4717-856c-6d4a12389578`).
Eave 6.0 m, total 8.6 m, roof `gable`, floors/opening rows 2,
front azimuth ~147deg. Features written in script: dormers:3, porch, logbands, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W. HELD: Footprint 97m2 too small for 19-room 2st inn+ell; likely a cabin resource/wrong resource, needs rematch
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/02001486.py`; packet `models/oregon/by-gers/39b75427-6b7f-4717-856c-6d4a12389578/model.gltf` +
`metadata.json` (108602 bytes, sha256 db5b505dd63d…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/02001486-Text.pdf`), nomination photos viewed (`02001486-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (97m2 too small for 19-room 2-story inn+ell, likely cabin/wrong resource); five-bay front rhythm and log porch posts per Sec7 emphasized; held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
