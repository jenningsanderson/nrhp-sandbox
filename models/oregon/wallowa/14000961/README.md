---
nrhp_ref: '14000961'
nrhp_refs_all:
- '14000961'
name: Lostine Pharmacy
state: oregon
county: Wallowa
county_slug: wallowa
city: Lostine
address: 125 OR 82
gers_id: faed6184-623f-422d-95b9-18e2cc5929ba
status: finished
publishable: true
held_reason: null
lon: -117.43255297692306
lat: 45.48825837692308
eave_height_m: 7.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000961.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000961.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000961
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
source_script: pipeline/manual/14000961.py
model_file: models/oregon/wallowa/models-by-gers/faed6184-623f-422d-95b9-18e2cc5929ba.gltf
index: models/oregon/wallowa/index.yaml
anchor:
  lon: -117.43255297692306
  lat: 45.48825837692308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000002bbd361bab5b5dc0a939d44a7cbe4640739aaa20ab5b5dc04767aa7180be46402305604daf5b5dc0b8acc26680be46404d840d4faf5b5dc04d0a3dac81be4640dc24500eb05b5dc0238b8faa81be46404765790db05b5dc0dcdec90281be4640e6f74729b25b5dc0caa1eafc80be464093f9ec25b25b5dc096dc17867ebe4640413278f3af5b5dc0a719f78b7ebe4640d6f14ef4af5b5dc0d755dc137fbe4640ac472b08af5b5dc0959460167fbe46408fe96404af5b5dc0af3ec3407cbe46402bbd361bab5b5dc0a939d44a7cbe4640
  bbox:
  - -117.4327491
  - 45.4881669
  - -117.4323185
  - 45.4883323
  index_anchor_offset_m: 9.04
---

# 14000961 — Lostine Pharmacy

125 OR 82, Lostine, Wallowa County, Oregon.

Status **finished**. GERS `faed6184-623f-422d-95b9-18e2cc5929ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000961.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14000961 — Lostine Pharmacy (Lostine)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text PDF with embedded photos (Photos PDF not digitized/placeholder); Section 7 read and embedded photos viewed.

Evidence: Sec7: 2st Bowlby stone rusticated two-part commercial, flat roof stepped stone parapet, wood storefront, segmental stone arches, 1st office wing; embedded photo stone storefront (Photos PDF placeholder)

Model: bespoke `pipeline/manual/14000961.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 386 m2, GERS `faed6184-623f-422d-95b9-18e2cc5929ba`).
Eave 7.4 m, total 8.1 m, roof `flat`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: cornice.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/14000961.py`; packet `models/oregon/by-gers/faed6184-623f-422d-95b9-18e2cc5929ba/model.gltf` +
`metadata.json` (283662 bytes, sha256 9a7cb962bbea…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/14000961-Text.pdf`), embedded Text-PDF photos viewed (Photos PDF placeholder/not digitized), render2 compared with photo/text.
Largest discrepancy fix: stepped stone parapet and one-story office wing were missing (render2 uniform block); stepped parapet, segmental stone arches and lower office-wing roofline added per Sec7/embedded photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
