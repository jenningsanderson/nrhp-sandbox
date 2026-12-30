---
nrhp_ref: '99000603'
nrhp_refs_all:
- '99000603'
name: Moore, Robert D., House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 545 NW Congress St.
gers_id: 8636c7d6-9793-4f3b-84ae-509ab0ddf923
status: held
publishable: false
held_reason: Footprint ~15.3x10.8m (50x35ft,165m2) vs nomination 38x26.5ft (11.6x8.1m,94m2) foursquare;
  oversize/merges adjacent mass, needs rematch
lon: -121.3194058
lat: 44.0578778
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000603.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000603.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000603
quality:
  verdict: held
  held_reason: Footprint ~15.3x10.8m (50x35ft,165m2) vs nomination 38x26.5ft (11.6x8.1m,94m2) foursquare;
    oversize/merges adjacent mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED
    from publishable by reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/99000603.py
model_file: models/oregon/deschutes/models-by-gers/8636c7d6-9793-4f3b-84ae-509ab0ddf923.gltf
index: models/oregon/deschutes/index.yaml
---

# 99000603 — Moore, Robert D., House

545 NW Congress St., Bend, Deschutes County, Oregon.

Status **held** — held: Footprint ~15.3x10.8m (50x35ft,165m2) vs nomination 38x26.5ft (11.6x8.1m,94m2) foursquare; oversize/merges adjacent mass, needs rematch. GERS `8636c7d6-9793-4f3b-84ae-509ab0ddf923`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000603.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED from publishable by reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000603 — Moore, Robert D., House (Bend)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/99000603-Text.pdf`, `99000603-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1921 American Foursquare Colonial Revival 2st clapboard, hip roof hip dormers E+N, boxed eaves, gabled entry cornice returns 2 square columns, bay window; photo foursquare/dormer

Model: bespoke `pipeline/manual/99000603.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 165 m2, GERS `8636c7d6-9793-4f3b-84ae-509ab0ddf923`).
Eave 6.4 m, total 8.8 m, roof `hip`, floors/opening rows 2.
Features written in script: dormers, pediment, chim, bay.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/99000603.py`; packet `models/oregon/by-gers/8636c7d6-9793-4f3b-84ae-509ab0ddf923/model.gltf` +
`metadata.json` (98149 bytes, sha256 0fa86f2bf59a…).

### Independent review (separate agent, did not sculpt)
Verdict: held (DEMOTED from publishable by reviewer)
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000603-Text.pdf`), nomination photos viewed (`99000603-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: DEMOTED publishable->held: footprint rectangle ~15.3x10.8m (50x35ft,165m2) contradicts Sec7 38x26.5ft (11.6x8.1m,94m2) foursquare even allowing sunroom/side porch/bay; merges adjacent mass, needs rematch; azimuth corrected to north main facade, entry pediment retained. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
