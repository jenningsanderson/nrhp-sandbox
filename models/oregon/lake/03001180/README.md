---
nrhp_ref: 03001180
nrhp_refs_all:
- 03001180
name: Lake County Round Sale Barn
state: oregon
county: Lake
county_slug: lake
city: Lakeview
address: 3531 S. 6th St.
gers_id: c233f190-974c-47bc-9445-50b1d552e944
status: held
publishable: false
held_reason: Footprint 61m2 irregular 9x9m fragment vs octagonal sale barn+sheds in photo; fragment only,
  needs rematch
lon: -120.3612631
lat: 42.1952565
eave_height_m: 4.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001180
quality:
  verdict: held
  held_reason: Footprint 61m2 irregular 9x9m fragment vs octagonal sale barn+sheds in photo; fragment
    only, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 61m2 irregular 9x9m fragment vs octagonal
    sale barn+sheds in photo; fragment only, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/03001180.py
model_file: models/oregon/lake/models-by-gers/c233f190-974c-47bc-9445-50b1d552e944.gltf
index: models/oregon/lake/index.yaml
---

# 03001180 — Lake County Round Sale Barn

3531 S. 6th St., Lakeview, Lake County, Oregon.

Status **held** — held: Footprint 61m2 irregular 9x9m fragment vs octagonal sale barn+sheds in photo; fragment only, needs rematch. GERS `c233f190-974c-47bc-9445-50b1d552e944`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001180.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 61m2 irregular 9x9m fragment vs octagonal sale barn+sheds in photo; fragment only, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 61m2 irregular 9x9m fragment vs octagonal sale barn+sheds in photo; fragment only, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03001180 — Lake County Round Sale Barn (Lakeview)**

Verdict: HELD — Footprint 61m2 irregular 9x9m fragment vs octagonal sale barn+sheds in photo; fragment only, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Octagonal round sale barn 1942, wood walls metal conical/hip roof, connected sheds/chutes; photo octagon+cone roof

Model: bespoke `pipeline/manual/03001180.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 61 m2, GERS `c233f190-974c-47bc-9445-50b1d552e944`).
Eave 4.2 m, total 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (monitor(b,b.cx,b.cy,w=3.0,d=3.0,h0=7.6,h=8.6)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/03001180.py`; packet `models/oregon/by-gers/c233f190-974c-47bc-9445-50b1d552e944/model.gltf` +
`metadata.json` (42273 bytes, sha256 4e5df7a51e28…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed (65ft-dia 40ft-high octagon vs 61m2 fragment); glass monitor replaced by roof cupola. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
