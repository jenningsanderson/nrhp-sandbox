---
nrhp_ref: '84002987'
nrhp_refs_all:
- '84002987'
name: Sutherlin Bank Building
state: oregon
county: Douglas
county_slug: douglas
city: Sutherlin
address: 101 W. Central Ave.
gers_id: 60bcacb9-46b7-4883-9935-e35049911a38
status: held
publishable: false
held_reason: Footprint 648m2 rect 28.6x22.5m vs bank 26x58ft=142m2; merges whole block, needs rematch/splitting
lon: -123.3137954
lat: 43.3903001
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002987.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002987.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002987
quality:
  verdict: held
  held_reason: Footprint 648m2 rect 28.6x22.5m vs bank 26x58ft=142m2; merges whole block, needs rematch/splitting
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merges-complex
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 648m2 rect 28.6x22.5m vs bank 26x58ft=142m2;
    merges whole block, needs rematch/splitting | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/84002987.py
model_file: models/oregon/douglas/models-by-gers/60bcacb9-46b7-4883-9935-e35049911a38.gltf
index: models/oregon/douglas/index.yaml
---

# 84002987 — Sutherlin Bank Building

101 W. Central Ave., Sutherlin, Douglas County, Oregon.

Status **held** — held: Footprint 648m2 rect 28.6x22.5m vs bank 26x58ft=142m2; merges whole block, needs rematch/splitting. GERS `60bcacb9-46b7-4883-9935-e35049911a38`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002987.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merges-complex

## Gaps

- Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W
- HELD: Footprint 648m2 rect 28.6x22.5m vs bank 26x58ft=142m2; merges whole block, needs rematch/splitting

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 648m2 rect 28.6x22.5m vs bank 26x58ft=142m2; merges whole block, needs rematch/splitting | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002987 — Sutherlin Bank Building (Sutherlin)**

Verdict: HELD — Footprint 648m2 rect 28.6x22.5m vs bank 26x58ft=142m2; merges whole block, needs rematch/splitting

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/84002987-Text.pdf, 84002987-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st sandstone bank 26'4x58ft beveled SE corner entry, rock-cut stone S/E smooth bands, brick N/W, flat roof cornice removed, stone lintels; photo stone corner bank

Model: bespoke `pipeline/manual/84002987.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 648 m2, GERS `60bcacb9-46b7-4883-9935-e35049911a38`).
Eave 7.6 m, total 8.3 m, roof `flat`, floors/opening rows 2,
front azimuth ~170deg. Features written in script: bands, cornice.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W. HELD: Footprint 648m2 rect 28.6x22.5m vs bank 26x58ft=142m2; merges whole block, needs rematch/splitting
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/84002987.py`; packet `models/oregon/by-gers/60bcacb9-46b7-4883-9935-e35049911a38/model.gltf` +
`metadata.json` (129295 bytes, sha256 e5d23e627197…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/84002987-Text.pdf`), nomination photos viewed (`84002987-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (648m2 vs bank 26x58ft=142m2, merges block); beveled SE corner entry, smooth stone bands and stone lintels per Sec7/photo added; held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
