---
nrhp_ref: '98000607'
nrhp_refs_all:
- '98000607'
name: Putnam, George Palmer and Dorothy Binney House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 606 NW Congress St.
gers_id: 72ad8ba0-2184-4ad7-a30b-a88b8b25664b
status: held
publishable: false
held_reason: Footprint 213m2 rectangle 13.4x15.7m vs nomination 36x43ft (11x13.1m,144m2) bungalow; oversize/merges
  porch-garage mass, needs rematch
lon: -121.3184186
lat: 44.0578385
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000607.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000607.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000607
quality:
  verdict: held
  held_reason: Footprint 213m2 rectangle 13.4x15.7m vs nomination 36x43ft (11x13.1m,144m2) bungalow; oversize/merges
    porch-garage mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 213m2 rectangle 13.4x15.7m vs nomination
    36x43ft (11x13.1m,144m2) bungalow; oversize/merges porch-garage mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/98000607.py
model_file: models/oregon/deschutes/models-by-gers/72ad8ba0-2184-4ad7-a30b-a88b8b25664b.gltf
index: models/oregon/deschutes/index.yaml
---

# 98000607 — Putnam, George Palmer and Dorothy Binney House

606 NW Congress St., Bend, Deschutes County, Oregon.

Status **held** — held: Footprint 213m2 rectangle 13.4x15.7m vs nomination 36x43ft (11x13.1m,144m2) bungalow; oversize/merges porch-garage mass, needs rematch. GERS `72ad8ba0-2184-4ad7-a30b-a88b8b25664b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000607.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Garage 18x20ft separate contributing not modelled as separate volume
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 213m2 rectangle 13.4x15.7m vs nomination 36x43ft (11x13.1m,144m2) bungalow; oversize/merges porch-garage mass, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000607 — Putnam, George Palmer and Dorothy Binney House (Bend)**

Verdict: Held — Footprint 213m2 rectangle 13.4x15.7m vs nomination 36x43ft (11x13.1m,144m2) bungalow; oversize/merges porch-garage mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/98000607-Text.pdf`, `98000607-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: 1.5st Craftsman end-gabled bungalow 36x43ft, coursed shingles painted cream, overhanging eaves exposed rafter tails/gallows brackets, lean-to front porch tapered square columns on shingle railing, shed dormer front+rear, window bays; photo west main facade porch+dormer+gable

Model: bespoke `pipeline/manual/98000607.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 213 m2, GERS `72ad8ba0-2184-4ad7-a30b-a88b8b25664b`).
Eave 3.6 m, total 6.4 m, roof `gable_par`, floors/opening rows 1,
front azimuth ~270deg. Features written in script: porch, dormer1, chimney1, bay.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Garage 18x20ft separate contributing not modelled as separate volume. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/98000607.py`; packet `models/oregon/by-gers/72ad8ba0-2184-4ad7-a30b-a88b8b25664b/model.gltf` +
`metadata.json` (64611 bytes, sha256 3d6bbb23c6dd…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/98000607-Text.pdf`), nomination photos viewed (`98000607-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (oversize footprint); three brick chimneys per Sec7 (was one) and larger shed dormer; held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
