---
nrhp_ref: '86000290'
nrhp_refs_all:
- '86000290'
name: Clark-Norton House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 127 N.W. D St.
gers_id: fde4f2cf-38b2-4fcb-9a27-f15e620c4a6f
status: finished
publishable: true
held_reason: null
lon: -123.3265549
lat: 42.44147746666666
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000290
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
source_script: pipeline/manual/86000290.py
model_file: models/oregon/josephine/models-by-gers/fde4f2cf-38b2-4fcb-9a27-f15e620c4a6f.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.3265549
  lat: 42.44147746666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000009bbba7bce7d45ec0ffe2be7a8138454079a6e1a5e5d45ec000451b36803845406d12cd4de5d45ec0f3aace6a81384540f0ae6994e4d45ec0bc5d8a0684384540cbe6bba5e6d45ec098af8163853845409bbba7bce7d45ec0ffe2be7a81384540
  bbox:
  - -123.3266441
  - 42.4414127
  - -123.3264514
  - 42.4415707
  index_anchor_offset_m: 1.54
---

# 86000290 — Clark-Norton House

127 N.W. D St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `fde4f2cf-38b2-4fcb-9a27-f15e620c4a6f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000290.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000290 — Clark-Norton House (Grants Pass)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/86000290-Text.pdf, 86000290-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1st Italianate brick 47x36ft flat roof parapet, north facade central door flanked large windows segmental arches, brick corbel ornament; photo brick flat-roof block arched openings

Model: bespoke `pipeline/manual/86000290.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 161 m2, GERS `fde4f2cf-38b2-4fcb-9a27-f15e620c4a6f`).
Eave 4.6 m, total 5.1 m, roof `flat`, floors/opening rows 1,
front azimuth ~24deg. Features written in script: cornice, bands.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/86000290.py`; packet `models/oregon/by-gers/fde4f2cf-38b2-4fcb-9a27-f15e620c4a6f/model.gltf` +
`metadata.json` (73833 bytes, sha256 8c80f5b73120…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/86000290-Text.pdf`), nomination photos viewed (`86000290-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: brick corbel ornament and segmental-arch north front were plain; corbelled brick cornice bands, parapet cap and arched central entry added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
