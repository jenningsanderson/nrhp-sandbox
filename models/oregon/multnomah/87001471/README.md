---
nrhp_ref: '87001471'
nrhp_refs_all:
- '87001471'
name: King, Samuel W., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1060 S.W. King Ave.
gers_id: 40afb83d-ffab-4a77-bfdd-8b109b075a91
status: finished
publishable: true
held_reason: null
lon: -122.69513535384615
lat: 45.52039398461538
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001471.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001471.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001471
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
source_script: pipeline/manual/87001471.py
model_file: models/oregon/multnomah/models-by-gers/40afb83d-ffab-4a77-bfdd-8b109b075a91.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69513535384615
  lat: 45.52039398461538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000f6d61b107cac5ec0d93400659dc24640f6d61b107cac5ec08cc5cac39dc24640c51b99477eac5ec0cd8646c19dc24640fbbb2d477eac5ec0ceba90589cc24640dde79daf7eac5ec0ceba90589cc246404828c7ae7eac5ec03f90172d9bc24640d12577337eac5ec03f90172d9bc2464007c60b337eac5ec0bd6f7ced99c24640550d67237cac5ec07cae00f099c24640b52ca9247cac5ec0d4ed91729cc24640d30039bc7bac5ec069ad68739cc246409d60a4bc7bac5ec0d93400659dc24640f6d61b107cac5ec0d93400659dc24640
  bbox:
  - -122.6952323
  - 45.5203225
  - -122.6950522
  - 45.5204396
  index_anchor_offset_m: 2.28
---

# 87001471 — King, Samuel W., House

1060 S.W. King Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `40afb83d-ffab-4a77-bfdd-8b109b075a91`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001471.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001471 — King, Samuel W., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/87001471-Text.pdf, 87001471-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2.5st Colonial Revival yellow weatherboard white trim, hip roof 4 pedimented dormers, west front Doric porch+deck, modillion cornice, brick chimney; photo yellow house dormer porch balcony

Model: bespoke `pipeline/manual/87001471.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 145 m2, GERS `40afb83d-ffab-4a77-bfdd-8b109b075a91`).
Eave 7.0 m, total 9.8 m, roof `hip`, floors/opening rows 3,
front azimuth ~270deg. Features written in script: porch2, columns:4, dormers:1, cornice, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: floating column entablature removed, porch+deck retained. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/87001471.py`; packet `models/oregon/by-gers/40afb83d-ffab-4a77-bfdd-8b109b075a91/model.gltf` +
`metadata.json` (126180 bytes, sha256 282c6162b557…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87001471-Text.pdf`), nomination photos viewed (`87001471-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: only one tiny dormer: Sec7/photo show large pedimented dormer(s) and Doric porch with deck/balcony; large pedimented dormer, porch columns and modillion cornice added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
