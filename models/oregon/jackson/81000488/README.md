---
nrhp_ref: '81000488'
nrhp_refs_all:
- '81000488'
name: McCall, John, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 153 Oak St.
gers_id: 99181c43-8276-4186-af45-ba52df9c3e8b
status: held
publishable: false
held_reason: Footprint 292m2 vs main 52x38ft=184m2 + rear ell; oversize, needs rematch/splitting check
lon: -122.7143193
lat: 42.1981992
eave_height_m: 7.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000488.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000488.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000488
quality:
  verdict: held
  held_reason: Footprint 292m2 vs main 52x38ft=184m2 + rear ell; oversize, needs rematch/splitting check
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 292m2 vs main 52x38ft=184m2 + rear ell; oversize,
    needs rematch/splitting check | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/81000488.py
model_file: models/oregon/jackson/models-by-gers/99181c43-8276-4186-af45-ba52df9c3e8b.gltf
index: models/oregon/jackson/index.yaml
---

# 81000488 — McCall, John, House

153 Oak St., Ashland, Jackson County, Oregon.

Status **held** — held: Footprint 292m2 vs main 52x38ft=184m2 + rear ell; oversize, needs rematch/splitting check. GERS `99181c43-8276-4186-af45-ba52df9c3e8b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000488.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W
- HELD: Footprint 292m2 vs main 52x38ft=184m2 + rear ell; oversize, needs rematch/splitting check

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 292m2 vs main 52x38ft=184m2 + rear ell; oversize, needs rematch/splitting check | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000488 — McCall, John, House (Ashland)**

Verdict: HELD — Footprint 292m2 vs main 52x38ft=184m2 + rear ell; oversize, needs rematch/splitting check

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/81000488-Text.pdf, 81000488-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st Italianate channel siding 52x38ft, low hip roof, facade 2 ornate polygonal bays + central balconette, bracketed cornice segmental arches; photo bays balconette

Model: bespoke `pipeline/manual/81000488.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 292 m2, GERS `99181c43-8276-4186-af45-ba52df9c3e8b`).
Eave 7.0 m, total 8.8 m, roof `hip`, floors/opening rows 2,
front azimuth ~288deg. Features written in script: bay2, balconies, cornice.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: oversized bay glazing removed, balconette/cornice retained. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W. HELD: Footprint 292m2 vs main 52x38ft=184m2 + rear ell; oversize, needs rematch/splitting check
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/81000488.py`; packet `models/oregon/by-gers/99181c43-8276-4186-af45-ba52df9c3e8b/model.gltf` +
`metadata.json` (221424 bytes, sha256 e8bc8a6e6ca5…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000488-Text.pdf`), nomination photos viewed (`81000488-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (292m2 vs 52x38ft=184m2 + rear ell); two ornate polygonal bays and central balconette per Sec7/photo added (render2 had none); held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
