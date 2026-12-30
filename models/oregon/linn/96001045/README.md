---
nrhp_ref: '96001045'
nrhp_refs_all:
- '96001045'
name: Maurer, Joseph and Barbara, House
state: oregon
county: Linn
county_slug: linn
city: Lebanon
address: 35168 Tennessee Rd.
gers_id: 44e03f76-5826-460c-a4ef-eaf52b62a037
status: finished
publishable: true
held_reason: null
lon: -122.92430154285715
lat: 44.60386008571429
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001045.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001045.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001045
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
source_script: pipeline/manual/96001045.py
model_file: models/oregon/linn/models-by-gers/44e03f76-5826-460c-a4ef-eaf52b62a037.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.92430154285715
  lat: 44.60386008571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000004a0dc8b928bb5ec0a3923a014d4d4640d9b0a6b228bb5ec07abda02a4b4d46402d848bcb27bb5ec0b6792d324b4d4640fee8e5c127bb5ec093f139c1484d4640e1a7604326bb5ec04c2bcfcd484d46404cff925426bb5ec002c985144d4d46404a0dc8b928bb5ec0a3923a014d4d4640
  bbox:
  - -122.9243607
  - 44.6037828
  - -122.9242104
  - 44.6039148
  index_anchor_offset_m: 5.63
---

# 96001045 — Maurer, Joseph and Barbara, House

35168 Tennessee Rd., Lebanon, Linn County, Oregon.

Status **finished**. GERS `44e03f76-5826-460c-a4ef-eaf52b62a037`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001045.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001045 — Maurer, Joseph and Barbara, House (Lebanon)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/96001045-Text.pdf, 96001045-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1.5st rural Gothic Revival, side-gable main + kitchen ell T-plan, north 3-bay facade, center wall dormer pointed-arch lancet, single-bay hip porch, shiplap, scissor gable trusses; photo distant white farmhouse

Model: bespoke `pipeline/manual/96001045.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 132 m2, GERS `44e03f76-5826-460c-a4ef-eaf52b62a037`).
Eave 4.2 m, total 6.8 m, roof `gable`, floors/opening rows 2,
front azimuth ~359deg. Features written in script: porch_small, gablets:1, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/96001045.py`; packet `models/oregon/by-gers/44e03f76-5826-460c-a4ef-eaf52b62a037/model.gltf` +
`metadata.json` (174620 bytes, sha256 bd61b62ef7b0…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/96001045-Text.pdf`), nomination photos viewed (`96001045-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: center Gothic wall dormer read as a tall blank tower; scissor-truss bargeboard and label headmoldings added and brick foundation band shown per Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
