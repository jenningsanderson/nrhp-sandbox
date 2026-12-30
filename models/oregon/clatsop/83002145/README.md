---
nrhp_ref: '83002145'
nrhp_refs_all:
- '83002145'
name: Clatsop County Jail (Old)
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 732 Duane St.
gers_id: 226a9db6-ea95-49a7-8513-2fc1b709da88
status: finished
publishable: true
held_reason: null
lon: -123.83547972000001
lat: 46.188558719999996
eave_height_m: 7.4
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002145
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/83002145.py
model_file: models/oregon/clatsop/models-by-gers/226a9db6-ea95-49a7-8513-2fc1b709da88.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.83547972000001
  lat: 46.188558719999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005895d81077f55ec088c4f3082418474080924c987af55ec04d36792524184740624b8fa67af55ec09cb11ead201847403a4e1b1f77f55ec06cff6f91201847405895d81077f55ec088c4f30824184740
  bbox:
  - -123.835611
  - 46.1884939
  - -123.8353922
  - 46.1886031
  index_anchor_offset_m: 2.04
---

# 83002145 — Clatsop County Jail (Old)

732 Duane St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `226a9db6-ea95-49a7-8513-2fc1b709da88`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002145.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bars/pilasters schematic
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002145 — Clatsop County Jail (Old) (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/83002145-Text.pdf`, `83002145-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Classical 2st reinforced concrete stucco 35x51ft axis E-W, east front 3 bays centre entrance, side elevations 5 bays, 29 barred 6-over-6 double-hung, corner pilasters block capitals, full Roman Doric entablature false pediment entrance, dentil cornice stepped parapet; photos south+east stucco temple-form barred windows

Model: bespoke `pipeline/manual/83002145.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 196 m2, GERS `226a9db6-ea95-49a7-8513-2fc1b709da88`).
Eave 7.4 m, total 8.3 m, roof `flat`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: pediment, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Bars/pilasters schematic. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/83002145.py`; packet `models/oregon/by-gers/226a9db6-ea95-49a7-8513-2fc1b709da88/model.gltf` +
`metadata.json` (96412 bytes, sha256 93e805eb0542…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/83002145-Text.pdf`), nomination photos viewed (`83002145-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: false pediment is only over centre entrance bay with stepped parapet behind (Sec7/photo); pediment narrowed, parapet raised, corner pilasters added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
