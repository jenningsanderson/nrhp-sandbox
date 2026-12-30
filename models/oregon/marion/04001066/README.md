---
nrhp_ref: '04001066'
nrhp_refs_all:
- '04001066'
name: Gordon House
state: oregon
county: Marion
county_slug: marion
city: Siverton
address: 879 W. Main St.
gers_id: 65733c03-bd53-498e-8302-545f00cb7e78
status: finished
publishable: true
held_reason: null
lon: -122.79172252307693
lat: 44.99634323846154
eave_height_m: 6.0
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001066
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
source_script: pipeline/manual/04001066.py
model_file: models/oregon/marion/models-by-gers/65733c03-bd53-498e-8302-545f00cb7e78.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.79172252307693
  lat: 44.99634323846154
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000009d7818a4aab25ec0178a2ab28c7f464007f5882cadb25ec01d8f19a88c7f464001d99024adb25ec0f0d46d9a887f4640368d92fcadb25ec09cd61297887f46404ecf60f8adb25ec0df13909b867f4640a80991c2abb25ec0444fcaa4867f4640cc6c46bcabb25ec0341e5b85837f464038f8c264aab25ec0b19b638a837f4640def4786baab25ec0fd885fb1867f4640d9655309aab25ec026080db3867f4640c123850daab25ec090cc34ab887f4640975c209caab25ec0674d87a9887f46409d7818a4aab25ec0178a2ab28c7f4640
  bbox:
  - -122.7918693
  - 44.9962012
  - -122.7916282
  - 44.9964812
  index_anchor_offset_m: 2.74
---

# 04001066 — Gordon House

879 W. Main St., Siverton, Marion County, Oregon.

Status **finished**. GERS `65733c03-bd53-498e-8302-545f00cb7e78`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04001066.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**04001066 — Gordon House (Siverton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/04001066-Text.pdf, 04001066-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: Wright Usonian T-plan 2st top/1st leg, flat roofs two levels copper, western redcedar siding + concrete block, perforated boards, cantilever balconies, carport; photo flat-roof Usonian

Model: bespoke `pipeline/manual/04001066.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 363 m2, GERS `65733c03-bd53-498e-8302-545f00cb7e78`).
Eave 6.0 m, total 6.7 m, roof `flat`, floors/opening rows 2,
front azimuth ~359deg. Features written in script: balconies, bands, glassfront, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/04001066.py`; packet `models/oregon/by-gers/65733c03-bd53-498e-8302-545f00cb7e78/model.gltf` +
`metadata.json` (160358 bytes, sha256 e75c5b430938…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/04001066-Text.pdf`), nomination photos viewed (`04001066-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: Usonian flat roofs read as uniform 2-story block; cantilever balcony, perforated-board screen, carport canopy and concrete-block base added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
