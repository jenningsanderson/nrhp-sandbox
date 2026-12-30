---
nrhp_ref: '90001587'
nrhp_refs_all:
- '90001587'
name: Hugo Community Baptist Church
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 6501 Hugo Rd.
gers_id: 33e00452-a0e2-4cb6-8a62-04bb8241d60f
status: held
publishable: false
held_reason: 'Footprint oversize/merged ML blob: 328m2 vs documented 39x45ft (~110m2) T-plan church; model
  at documented scale, needs rematch'
lon: -123.4019082
lat: 42.5846748
eave_height_m: 3.4
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001587
quality:
  verdict: held
  held_reason: 'Footprint oversize/merged ML blob: 328m2 vs documented 39x45ft (~110m2) T-plan church;
    model at documented scale, needs rematch'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: area 328m2 vs ~110m2 documented; dims 27.0x18.6m vs 13.7x11.9m overall
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001587.py
model_file: models/oregon/josephine/models-by-gers/33e00452-a0e2-4cb6-8a62-04bb8241d60f.gltf
index: models/oregon/josephine/index.yaml
---

# 90001587 — Hugo Community Baptist Church

6501 Hugo Rd., Grants Pass, Josephine County, Oregon.

Status **held** — held: Footprint oversize/merged ML blob: 328m2 vs documented 39x45ft (~110m2) T-plan church; model at documented scale, needs rematch. GERS `33e00452-a0e2-4cb6-8a62-04bb8241d60f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001587.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

area 328m2 vs ~110m2 documented; dims 27.0x18.6m vs 13.7x11.9m overall

## Gaps

- HELD: ML footprint 328m2/27.0x18.6m vs documented 39x45ft T-plan ~110m2; model at documented scale inside polygon, rematch required
- Parsonage/teacherage (2nd contributing building) outside matched footprint, omitted and labelled; rafter tails/verge boards simplified

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001587 Hugo Community Baptist Church — manual review**

- Verdict: **HELD**; GERS `33e00452-a0e2-4cb6-8a62-04bb8241d60f`; script `pipeline/manual/90001587.py`
- Model: `models/oregon/by-gers/33e00452-a0e2-4cb6-8a62-04bb8241d60f/model.gltf` (58122 bytes, 366 tris, eave 3.4m total 7.6m, held=True)
- Sources: Text S7 read; Photos PDF pp.1,3,5,7,9 rendered and VIEWED (front, fellowship+ramp, rear, parsonage).
- Renders: render1, render2 (iterations=2)

### Evidence
Craftsman shiplap, 24x37ft steep-gable sanctuary, W vestibule+louvered belfry+cross, E lean-to, N fellowship ell, S3/N1 sash, overall 39x45ft

### Iteration (render vs photo)
Render1 az200 hid S bays, belfry read as dormer -> az320 W-front+S photo view, belfry taller/wider (total 7.6m). Render2 viewed.

### Gaps / held
HELD ML footprint 328m2/27x18.6m vs documented T-plan ~110m2; model at documented scale, rematch required. Contributing parsonage outside footprint omitted/labelled

### Independent review (iteration 3, 2026-12-27) — reviewer did NOT sculpt
- Verdict: **HELD (preserved)**; held=True (preserved, no demote/promote)
- Sources re-read/viewed: cache Text S7 read; Photos pp.1/3/5/7/9 viewed (p.1 setting, p.9 parsonage). Render2, script, REVIEW, metadata checked.
- Largest discrepancy fixed: Belfry had a pyramid cap and small brown cross on its face; changed to GABLED belfry roof (front gable, Photo p.3) with large white cross on vestibule gable below belfry, vestibule side sash added; total height 7.6->7.45m.
- Rerun `python3 pipeline/manual/90001587.py 3` -> render3 VIEWED; fix reads correctly in render3 (far-side openings showing through roof in oblique painter render are a preview artifact, not geometry).
- Model now 63593 bytes, 404 tris, eave 3.4m total 7.45m. Metadata iterations=3, renders 1-3, independentReview recorded. No manifest/progress/NPS touched.
