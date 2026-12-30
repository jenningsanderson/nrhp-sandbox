---
nrhp_ref: '11000295'
nrhp_refs_all:
- '11000295'
name: Klamath County Armory & Auditorium
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 1451 Main St.
gers_id: eff4b350-d6d1-4c37-a9ae-bbd99a3e3372
status: finished
publishable: true
held_reason: null
lon: -121.7748714
lat: 42.2288035
eave_height_m: 8.0
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000295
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
source_script: pipeline/manual/11000295.py
model_file: models/oregon/klamath/models-by-gers/eff4b350-d6d1-4c37-a9ae-bbd99a3e3372.gltf
index: models/oregon/klamath/index.yaml
---

# 11000295 — Klamath County Armory & Auditorium

1451 Main St., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `eff4b350-d6d1-4c37-a9ae-bbd99a3e3372`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000295.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000295 — Klamath County Armory & Auditorium (Klamath Falls)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text PDF with embedded photos (Photos PDF not digitized/placeholder); Section 7 read and embedded photos viewed.

Evidence: Sec7: 2st Art Deco armory multi-color rough brick, vaulted drill-hall roof + flat roofs, tall windows engaged columns cast-stone pilasters, faces SW; embedded photos brick armory + vaulted hall (Photos PDF not digitized, photos in Text PDF)

Model: bespoke `pipeline/manual/11000295.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 2204 m2, GERS `eff4b350-d6d1-4c37-a9ae-bbd99a3e3372`).
Eave 8.0 m, total 12.5 m, roof `barrel`, floors/opening rows 2,
front azimuth ~156deg. Features written in script: bands, cornice.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: barrel roof sail overhanging footprint replaced with hip vault mass. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/11000295.py`; packet `models/oregon/by-gers/eff4b350-d6d1-4c37-a9ae-bbd99a3e3372/model.gltf` +
`metadata.json` (522598 bytes, sha256 a3067e7952c0…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/11000295-Text.pdf`), embedded Text-PDF photos viewed (Photos PDF placeholder/not digitized), render2 compared with photo/text.
Largest discrepancy fix: vaulted drill-hall roof was approximated by a hip slab and tall windows/pilasters missing; barrel vault over central hall, engaged pilasters and tall window strips added per Sec7/embedded photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
