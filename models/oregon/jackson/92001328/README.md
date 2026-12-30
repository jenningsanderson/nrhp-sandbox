---
nrhp_ref: '92001328'
nrhp_refs_all:
- '92001328'
name: Peerless Rooms Building
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 243--249 Fourth St.
gers_id: 0d765a37-76d8-4204-8106-0d8515d1e3b9
status: finished
publishable: true
held_reason: null
lon: -122.7077554
lat: 42.19756114
eave_height_m: 7.8
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001328
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 207m2 rect 25.7x8m vs nomination 25x65ft=151m2;
    length oversize/merges rear addition, needs rematch | Verdict: held independentReviewNote: same-agent
    critical judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/92001328.py
model_file: models/oregon/jackson/models-by-gers/0d765a37-76d8-4204-8106-0d8515d1e3b9.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.7077554
  lat: 42.19756114
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000f05af8b04dad5ec074e6c3584b194540eac836154ead5ec0bdcc0b0b491945404682042049ad5ec0ac3940304719454081b45abb48ad5ec06353f87d49194540f05af8b04dad5ec074e6c3584b194540
  bbox:
  - -122.7078908
  - 42.197485
  - -122.7075642
  - 42.1976119
  index_anchor_offset_m: 2.69
---

# 92001328 — Peerless Rooms Building

243--249 Fourth St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `0d765a37-76d8-4204-8106-0d8515d1e3b9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001328.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Length 25.8 vs 19.8m rear addition merged, assumptive lobe

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 207m2 rect 25.7x8m vs nomination 25x65ft=151m2; length oversize/merges rear addition, needs rematch | Verdict: held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001328 — Peerless Rooms Building (Ashland)**

Verdict: HELD — Footprint 207m2 rect 25.7x8m vs nomination 25x65ft=151m2; length oversize/merges rear addition, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/92001328-Text.pdf, 92001328-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st vernacular brick commercial 25x65ft, flat roof cornice band, dual storefront transoms, paired arch-top 2nd windows main facade; photo brick block arch windows

Model: bespoke `pipeline/manual/92001328.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 207 m2, GERS `0d765a37-76d8-4204-8106-0d8515d1e3b9`).
Eave 7.2 m, total 7.9 m, roof `flat`, floors/opening rows 2,
front azimuth ~104deg. Features written in script: cornice.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W. HELD: Footprint 207m2 rect 25.7x8m vs nomination 25x65ft=151m2; length oversize/merges rear addition, needs rematch
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/92001328.py`; packet `models/oregon/by-gers/0d765a37-76d8-4204-8106-0d8515d1e3b9/model.gltf` +
`metadata.json` (211080 bytes, sha256 23eea39d0994…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92001328-Text.pdf`), nomination photos viewed (`92001328-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (207m2/25.7m length vs 25x65ft=151m2); dual storefront transoms, paired arch-top second windows and cornice band per Sec7/photo emphasized; held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
