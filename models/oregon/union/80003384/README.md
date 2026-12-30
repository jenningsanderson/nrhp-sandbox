---
nrhp_ref: '80003384'
nrhp_refs_all:
- '80003384'
name: Administration Building
state: oregon
county: Union
county_slug: union
city: La Grande
address: 8th Street and K Avenue
gers_id: 019e886a-d431-4741-a1d8-63ea7007529f
status: finished
publishable: true
held_reason: null
lon: -118.09033014615385
lat: 45.32148904615384
eave_height_m: 10.5
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003384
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
source_script: pipeline/manual/80003384.py
model_file: models/oregon/union/models-by-gers/019e886a-d431-4741-a1d8-63ea7007529f.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -118.09033014615385
  lat: 45.32148904615384
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000089dcc2a9c5855dc097bbe01d2aa94640f2666897ca855dc056fa64202aa94640f2666897ca855dc074ffa21529a946409c53c900d0855dc0323e271829a94640fb720b02d0855dc0a07c8b9823a94640a4b217c0ca855dc0e23d079623a946406f1283c0ca855dc01857016322a9464054f71274c5855dc05a187d6022a946408997a773c5855dc0cacd267623a94640384fd081c0855dc077cfcb7223a946404470b77fc0855dc027d824e428a94640533c2eaac5855dc07ad67fe728a9464089dcc2a9c5855dc097bbe01d2aa94640
  bbox:
  - -118.0908208
  - 45.3213616
  - -118.0898742
  - 45.3215981
  index_anchor_offset_m: 1.71
---

# 80003384 — Administration Building

8th Street and K Avenue, La Grande, Union County, Oregon.

Status **finished**. GERS `019e886a-d431-4741-a1d8-63ea7007529f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003384.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003384 — Administration Building (La Grande)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/80003384-Text.pdf, 80003384-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: Italian Renaissance palatial stucco concrete, central pavilion flanking wings 85x242ft, basement+2 floors, hip red terra cotta tile, cast stone, south entrance; photo stucco palace hip tile terrace

Model: bespoke `pipeline/manual/80003384.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 1569 m2, GERS `019e886a-d431-4741-a1d8-63ea7007529f`).
Eave 10.5 m, total 13.8 m, roof `hip`, floors/opening rows 3,
front azimuth ~180deg. Features written in script: pediment, columns:6, balconies, bands, archfront.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/80003384.py`; packet `models/oregon/by-gers/019e886a-d431-4741-a1d8-63ea7007529f/model.gltf` +
`metadata.json` (796287 bytes, sha256 9d1b43fe254e…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003384-Text.pdf`), nomination photos viewed (`80003384-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: central pavilion/grand stair terrace were weak on the long hip block; central pavilion pediment, arched south entrance and terrace stair blocks added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
