---
nrhp_ref: '79002065'
nrhp_refs_all:
- '79002065'
name: Carter, E. V., House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 505 Siskiyou Blvd.
gers_id: c0b62296-8f66-4b50-94e0-d83ba19fd55f
status: held
publishable: false
held_reason: Footprint 316m2/23x26m vs nomination 35x55ft (10.7x16.8m,179m2) house; merges adjacent mass,
  needs rematch
lon: -122.7077624
lat: 42.1937107
eave_height_m: 3.9
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002065
quality:
  verdict: held
  held_reason: Footprint 316m2/23x26m vs nomination 35x55ft (10.7x16.8m,179m2) house; merges adjacent
    mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 316m2/23x26m vs nomination 35x55ft (10.7x16.8m,179m2)
    house; merges adjacent mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/79002065.py
model_file: models/oregon/jackson/models-by-gers/c0b62296-8f66-4b50-94e0-d83ba19fd55f.gltf
index: models/oregon/jackson/index.yaml
---

# 79002065 — Carter, E. V., House

505 Siskiyou Blvd., Ashland, Jackson County, Oregon.

Status **held** — held: Footprint 316m2/23x26m vs nomination 35x55ft (10.7x16.8m,179m2) house; merges adjacent mass, needs rematch. GERS `c0b62296-8f66-4b50-94e0-d83ba19fd55f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Four roof gables simplified hip+dormers
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 316m2/23x26m vs nomination 35x55ft (10.7x16.8m,179m2) house; merges adjacent mass, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002065 — Carter, E. V., House (Ashland)**

Verdict: Held — Footprint 316m2/23x26m vs nomination 35x55ft (10.7x16.8m,179m2) house; merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/79002065-Text.pdf`, `79002065-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Queen Anne 1.5st wood frame 35ft front x55ft side, hipped roof with deck + four gables, hipped dormers, wood shingles, entrance porch duplicating roof (gable from hip), two bay windows one angling front corner, segmental-arch sash; photos south front gable+porch+bay, east bay

Model: bespoke `pipeline/manual/79002065.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 316 m2, GERS `c0b62296-8f66-4b50-94e0-d83ba19fd55f`).
Eave 3.9 m, total 7.2 m, roof `hip`, floors/opening rows 1,
front azimuth ~180deg. Features written in script: porch, bay, dormer2, chimney2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Four roof gables simplified hip+dormers. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/79002065.py`; packet `models/oregon/by-gers/c0b62296-8f66-4b50-94e0-d83ba19fd55f/model.gltf` +
`metadata.json` (83417 bytes, sha256 53e2aa4eed4a…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/79002065-Text.pdf`), nomination photos viewed (`79002065-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (merged footprint); front gable extending from hip roof (entrance porch duplicates roof, Sec7/photo) added as gablet. Regenerated bespoke script (no procedural generator), render3 saved: render3.
