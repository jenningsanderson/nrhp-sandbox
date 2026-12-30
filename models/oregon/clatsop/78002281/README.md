---
nrhp_ref: '78002281'
nrhp_refs_all:
- '78002281'
name: Hobson, John, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 469 Bond St.
gers_id: 9050bd19-8958-4131-9096-af78b090880e
status: finished
publishable: true
held_reason: null
lon: -123.8379815
lat: 46.18962278
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002281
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
source_script: pipeline/manual/78002281.py
model_file: models/oregon/clatsop/models-by-gers/9050bd19-8958-4131-9096-af78b090880e.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.8379815
  lat: 46.18962278
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f6fc1f16a0f55ec0acdd1be846184740a6817a8ea3f55ec0e294b9f9461847400cbdb497a3f55ec0018cc289431847405b385a1fa0f55ec0ccd4247843184740f6fc1f16a0f55ec0acdd1be846184740
  bbox:
  - -123.8381099
  - 46.189559
  - -123.8378959
  - 46.189666
  index_anchor_offset_m: 2.0
---

# 78002281 — Hobson, John, House

469 Bond St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `9050bd19-8958-4131-9096-af78b090880e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002281.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Stickwork schematic band
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002281 — Hobson, John, House (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/78002281-Text.pdf`, `78002281-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Stick Style 2st frame modified T-plan gabled roofs clapboard, veranda encompassing three sides original wing, superimposed projecting bays end north wing, chequered/Stick decoration gable, tall 1-over-1 sash, raised basement; photos east/north veranda bays patterned gable

Model: bespoke `pipeline/manual/78002281.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 191 m2, GERS `9050bd19-8958-4131-9096-af78b090880e`).
Eave 6.6 m, total 9.2 m, roof `gable_perp`, floors/opening rows 2,
front azimuth ~0deg. Features written in script: porch, bay, band, chimney1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Stickwork schematic band. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/78002281.py`; packet `models/oregon/by-gers/9050bd19-8958-4131-9096-af78b090880e/model.gltf` +
`metadata.json` (104119 bytes, sha256 7d8fb7fb635e…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/78002281-Text.pdf`), nomination photos viewed (`78002281-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: veranda encompasses three sides of original wing (Sec7/photo), only north porch was modelled; east and west verandas added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
