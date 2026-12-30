---
nrhp_ref: '78002301'
nrhp_refs_all:
- '78002301'
name: Port-Manning House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 4922 Halls Ferry Rd., S.
gers_id: 31457fc1-ccee-44b9-aaeb-3624c6324a39
status: finished
publishable: true
held_reason: null
lon: -123.1314172
lat: 44.8809129
eave_height_m: 7.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002301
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
source_script: pipeline/manual/78002301.py
model_file: models/oregon/marion/models-by-gers/31457fc1-ccee-44b9-aaeb-3624c6324a39.gltf
index: models/oregon/marion/index.yaml
---

# 78002301 — Port-Manning House

4922 Halls Ferry Rd., S., Salem, Marion County, Oregon.

Status **finished**. GERS `31457fc1-ccee-44b9-aaeb-3624c6324a39`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002301.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bracket/cresting ornament schematic
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002301 — Port-Manning House (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/78002301-Text.pdf`, `78002301-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: 2st 54x36ft tongue-and-groove cedar, hipped roof paired brackets/pendants paneled frieze, iron cresting 4ft at ridge, two 1st polygonal bays arcuated windows, front porch offset west on north facade; photo north elevation tall Italianate, bay + porch

Model: bespoke `pipeline/manual/78002301.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 153 m2, GERS `31457fc1-ccee-44b9-aaeb-3624c6324a39`).
Eave 7.0 m, total 9.2 m, roof `hip`, floors/opening rows 2,
front azimuth ~0deg. Features written in script: porch, bay, crest, chimney1, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Bracket/cresting ornament schematic. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/78002301.py`; packet `models/oregon/by-gers/31457fc1-ccee-44b9-aaeb-3624c6324a39/model.gltf` +
`metadata.json` (122000 bytes, sha256 3a2013975549…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/78002301-Text.pdf`), nomination photos viewed (`78002301-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: iron ridge cresting was floating at front eave height; moved cresting to the hip ridge line per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
