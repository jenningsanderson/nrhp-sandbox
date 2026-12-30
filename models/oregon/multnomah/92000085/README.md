---
nrhp_ref: '92000085'
nrhp_refs_all:
- '92000085'
name: Parkview Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1760 NE. Irving St.
gers_id: 0f6044a5-3359-4592-90b7-8831a2c5e04a
status: held
publishable: false
held_reason: Listing is nine 2st apartment buildings on 4.5 acres courtyard complex; single 347m2 long
  footprint is one building fragment of complex, needs multi-packet
lon: -122.6481911
lat: 45.527409
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000085
quality:
  verdict: held
  held_reason: Listing is nine 2st apartment buildings on 4.5 acres courtyard complex; single 347m2 long
    footprint is one building fragment of complex, needs multi-packet
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-complex-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Listing is nine 2st apartment buildings on 4.5 acres
    courtyard complex; single 347m2 long footprint is one building fragment of complex, needs multi-packet
    | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/92000085.py
model_file: models/oregon/multnomah/models-by-gers/0f6044a5-3359-4592-90b7-8831a2c5e04a.gltf
index: models/oregon/multnomah/index.yaml
---

# 92000085 — Parkview Apartments

1760 NE. Irving St., Portland, Multnomah County, Oregon.

Status **held** — held: Listing is nine 2st apartment buildings on 4.5 acres courtyard complex; single 347m2 long footprint is one building fragment of complex, needs multi-packet. GERS `0f6044a5-3359-4592-90b7-8831a2c5e04a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000085.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-complex-fragment

## Gaps

- Eight other buildings/garages absent
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Listing is nine 2st apartment buildings on 4.5 acres courtyard complex; single 347m2 long footprint is one building fragment of complex, needs multi-packet | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000085 — Parkview Apartments (Portland)**

Verdict: Held — Listing is nine 2st apartment buildings on 4.5 acres courtyard complex; single 347m2 long footprint is one building fragment of complex, needs multi-packet

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/92000085-Text.pdf`, `92000085-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Georgian Revival apartment complex nine 2st buildings groups sally ports courtyard, red oversized wire-cut brick veneer whitewash traces, belt course 2nd floor + frieze course, hipped roofs 10/12 wood shakes, entrances metal canopy trellis or arched tympanum sidelights; photos brick hip-roof blocks entrance detail courtyard

Model: bespoke `pipeline/manual/92000085.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 347 m2, GERS `0f6044a5-3359-4592-90b7-8831a2c5e04a`).
Eave 6.4 m, total 9.2 m, roof `hip`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: porch, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Eight other buildings/garages absent. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/92000085.py`; packet `models/oregon/by-gers/0f6044a5-3359-4592-90b7-8831a2c5e04a/model.gltf` +
`metadata.json` (171604 bytes, sha256 727420d5cedb…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92000085-Text.pdf`), nomination photos viewed (`92000085-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (nine-building complex, single footprint fragment); frieze course under gutter and entrance canopy added per Sec7, held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
