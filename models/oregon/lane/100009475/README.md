---
nrhp_ref: '100009475'
nrhp_refs_all:
- '100009475'
name: Springfield High School
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 525 Mill Street
gers_id: 4b0705b5-ffc7-4fb7-ad88-dbaa4eabf438
status: finished
publishable: true
held_reason: null
lon: -123.02511323076922
lat: 44.05022194615385
eave_height_m: 8.9
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009475.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009475.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009475
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100009475.py
model_file: models/oregon/lane/models-by-gers/4b0705b5-ffc7-4fb7-ad88-dbaa4eabf438.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.02511323076922
  lat: 44.05022194615385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000102620819ac15ec031708ad871064640fb2c85f6a0c15ec07e3be4c171064640c575e7e4a0c15ec019af7955670646401c5e10919ac15ec0cbe31f6c67064640b11de7919ac15ec00c8bf61d68064640fe2ac0779bc15ec0b98c9b1a6806464028aa6d799bc15ec0bed3090d69064640ff8c1c339ac15ec0a7913b116906464058a76f3e9ac15ec0560a26a36f06464017e98f7a99c15ec01449aaa56f064640db430c8599c15ec0ff21fdf675064640b722d6879ac15ec0ac23a2f375064640102620819ac15ec031708ad871064640
  bbox:
  - -123.0254494
  - 44.0500285
  - -123.0249926
  - 44.050475
  index_anchor_offset_m: 11.27
---

# 100009475 — Springfield High School

525 Mill Street, Springfield, Lane County, Oregon.

Status **finished**. GERS `4b0705b5-ffc7-4fb7-ad88-dbaa4eabf438`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009475.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Detached 1938 shop (2nd contributing building) not in this GERS footprint -- not modelled
- Addition (1930s) height/fenestration not documented in substitutes; modelled at main height with same rhythm, labelled uncertain
- Front assumed west to Mill St (east side of Mill between D/E per substitute); verify in independent review

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100009475 Springfield High School — REVIEW**

Status: **publishable** (substitute-sourced; verify front/addition in independent review)

Evidence: Nomination Text+Photos both `.bad`/not digitized — SUBSTITUTE sources viewed, labelled; NOT nomination-reviewed: Lookout Eugene-Springfield 2025 article with modern + 1950 photos, Campfire Collaborative summary quoting nomination. 1921 Classical Revival painted-stucco concrete, raised basement + 2 floors, central pedimented pavilion, columns, arched entry, five-sided window over door, paired double-hung windows, flat roof/wide cornice. Overture height 8.87m adopted.

Iteration: Render1 pediment/pavilion read flat, rear viewpoint; render2 pediment raised, west principal viewpoint (az -60) vs substitute photos: pale stucco block, central pavilion, paired windows read correctly.

Gaps/held: Detached 1938 shop (2nd contributing building) not in footprint, not modelled. 1930s addition height/fenestration undocumented in substitutes — modelled at main height, labelled uncertain. Front assumed west to Mill St.

Script: `pipeline/manual/100009475.py` · Renders: render1, render2

### Independent review (iteration 3, reviewer did not sculpt) — verdict: publishable, substitute-sourced (held=false preserved; NOT nomination-reviewed)

Nomination Text+Photos both .bad/not digitized -- labelled SUBSTITUTE sources: Lookout/Campfire summaries consulted via search snippets this pass (direct page fetches failed; relied on labelled substitute evidence in script/metadata), confirming 1921 Classical Revival painted stucco, large central bay, four pilasters, five-sided window, arch/columns at entry, 1930s addition, detached 1938 shop; viewed render2, script, metadata. Front west to Mill St consistent with east-side-of-Mill substitute wording.

Fixes: Central bay read as thin round columns + washed-out pediment vs substitute 'large central bay with four pilasters': bay widened 9.2->10.6m, thin columns replaced with four flat pilasters, pediment lowered/widened and trim-coloured for legibility (total 11.5m). Render3 viewed: central bay/pilasters/pediment read clearer.

Remaining: Detached 1938 shop not in footprint, not modelled; 1930s addition height/fenestration undocumented in substitutes, modelled at main height labelled uncertain; pediment form from sculptor's substitute-photo viewing, not independently photo-verified this pass.

Renders: render1, render2, render3 (painter-sort artifacts in PNG are render-only; glTF double-sided). Metadata iterations=3 with `independentReview`.
