---
nrhp_ref: '81000489'
nrhp_refs_all:
- '81000489'
name: Pracht, Humboldt, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 234 Vista St.
gers_id: e7350376-5c70-4662-932e-2e9fb8393552
status: held
publishable: false
held_reason: Footprint 326m2/14-22m vs nomination ~45x45ft (13.7x13.7m,188m2); oversize/merges veranda-adjacent
  mass, needs rematch
lon: -122.7136183
lat: 42.1939675
eave_height_m: 5.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000489.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000489.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000489
quality:
  verdict: held
  held_reason: Footprint 326m2/14-22m vs nomination ~45x45ft (13.7x13.7m,188m2); oversize/merges veranda-adjacent
    mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 326m2/14-22m vs nomination ~45x45ft (13.7x13.7m,188m2);
    oversize/merges veranda-adjacent mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/81000489.py
model_file: models/oregon/jackson/models-by-gers/e7350376-5c70-4662-932e-2e9fb8393552.gltf
index: models/oregon/jackson/index.yaml
---

# 81000489 — Pracht, Humboldt, House

234 Vista St., Ashland, Jackson County, Oregon.

Status **held** — held: Footprint 326m2/14-22m vs nomination ~45x45ft (13.7x13.7m,188m2); oversize/merges veranda-adjacent mass, needs rematch. GERS `e7350376-5c70-4662-932e-2e9fb8393552`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000489.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Footprint 326m2/14-22m vs nomination ~45x45ft (13.7x13.7m,188m2); oversize/merges veranda-adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 326m2/14-22m vs nomination ~45x45ft (13.7x13.7m,188m2); oversize/merges veranda-adjacent mass, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000489 — Pracht, Humboldt, House (Ashland)**

Verdict: Held — Footprint 326m2/14-22m vs nomination ~45x45ft (13.7x13.7m,188m2); oversize/merges veranda-adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/81000489-Text.pdf`, `81000489-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1910 Bungalow 2st+basement ~45x45ft, transverse gable, pair front dormers, veranda full facade 4 piers, deep reddish-brown lap siding white trim, east brick chimney; photo dark veranda/dormers

Model: bespoke `pipeline/manual/81000489.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 326 m2, GERS `e7350376-5c70-4662-932e-2e9fb8393552`).
Eave 5.8 m, total 8.6 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, dormers, chim.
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
Held packet excluded from publishable; needs rematch/split before publishing. Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/81000489.py`; packet `models/oregon/by-gers/e7350376-5c70-4662-932e-2e9fb8393552/model.gltf` +
`metadata.json` (131828 bytes, sha256 e460e7fb7e50…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000489-Text.pdf`), nomination photos viewed (`81000489-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed: oversize footprint vs ~45x45ft house; render2 rear, pair of front dormers/veranda invisible, azimuth corrected to east front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
