---
nrhp_ref: '90001522'
nrhp_refs_all:
- '90001522'
name: Kenton Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 8303--8319 N. Denver Ave.
gers_id: 58e1e869-7a8c-4c25-94f8-f2fd4fc8914b
status: held
publishable: false
held_reason: 'Footprint contradicted by nomination: queue/Overture footprint 9.4x15.1m/143m2 vs nomination
  Denver facade 100ft, McClellan frontage 155ft, parcel 15,500sqft (100x155ft); model is a fragment, not
  the building. Demoted by independent review; do not publish as sited.'
lon: -122.6871216
lat: 45.5832635
eave_height_m: 12.0
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001522.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001522.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001522
quality:
  verdict: held
  held_reason: 'Footprint contradicted by nomination: queue/Overture footprint 9.4x15.1m/143m2 vs nomination
    Denver facade 100ft, McClellan frontage 155ft, parcel 15,500sqft (100x155ft); model is a fragment,
    not the building. Demoted by independent review; do not publish as sited.'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint contradicted by nomination: queue/Overture footprint 9.4x15.1m/143m2
    vs nomination Denver facade 100ft, McClellan frontage 155ft, parcel 15,500sqft (100x155ft); model
    is a fragment, not the building. Demoted by independent review; do not publish as sited.'
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: **HELD FOR REMATCH** (held=true) — demoted by independent
    review, see below | Verdict: **HELD_FOR_REMATCH** (held=true) independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001522.py
model_file: models/oregon/multnomah/models-by-gers/58e1e869-7a8c-4c25-94f8-f2fd4fc8914b.gltf
index: models/oregon/multnomah/index.yaml
---

# 90001522 — Kenton Hotel

8303--8319 N. Denver Ave., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint contradicted by nomination: queue/Overture footprint 9.4x15.1m/143m2 vs nomination Denver facade 100ft, McClellan frontage 155ft, parcel 15,500sqft (100x155ft); model is a fragment, not the building. Demoted by independent review; do not publish as sited.. GERS `58e1e869-7a8c-4c25-94f8-f2fd4fc8914b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001522.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint contradicted by nomination: queue/Overture footprint 9.4x15.1m/143m2 vs nomination Denver facade 100ft, McClellan frontage 155ft, parcel 15,500sqft (100x155ft); model is a fragment, not the building. Demoted by independent review; do not publish as sited.

## Gaps

- Cast-stone block coursing/rock face not modelled (flat mustard skim-coat colour from text); storefront sash simplified; skylight (1924, text) omitted - not visible in photos
- Render1: east 7-bay facade + cornice consoles read well; roof parapet tray and south ground openings covered in painter render - flat roof raised over parapet, south openings made prouder, fire-escape platforms slimmed for render2
- Independent review: HELD: needs correct/full footprint rematch and resculpt at true 30.5x47.2m scale; bay counts in current model are fragment-scale.

## Judge / review summary

Review verdicts: Verdict: **HELD FOR REMATCH** (held=true) — demoted by independent review, see below | Verdict: **HELD_FOR_REMATCH** (held=true) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001522 Kenton Hotel, Portland — manual model review**

Verdict: **HELD FOR REMATCH** (held=true) — demoted by independent review, see below

### Evidence
Nomination Text (17pp, S7 read) + Photos (18pp viewed, contact sheet + east elevation full page). 1910 3-story cast-stone, mustard skim-coat, Denver Ave storefronts, 7 upper bays, cornice on 5 consoles east only, central fire escape, asphalt roof. Queue: 143m2, 12.8m/3fl, footprint 9.4x15.1m fits 7-bay east facade.

### Iterations (render1 -> render2, both viewed)
R1: east facade/cornice/fire escape read vs photo; roof parapet tray, south ground openings painter-covered. Fixed: roof slab, prouder south openings, slim fire-escape platforms. R2 viewed: matches photo massing/bays.

Renders: render1, render2. Script: `pipeline/manual/90001522.py` (bespoke, Overture footprint-rooted via B class, no generic generator, no photo textures).

### Gaps
Block coursing/rock-face, storefront sash, 1924 skylight omitted. No held reason: footprint/address/name agree.

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **HELD_FOR_REMATCH** (held=true)

Evidence: Cache Text S7 read + Photos viewed (corner/long elevations). Photos confirm long 3-story block far larger than footprint.

Largest fix (render2 -> render3, render3 viewed): Segmented solid roof cap (render2 open-tray/triangle); geometry retained in packet but held.

Remaining gaps: HELD: needs correct/full footprint rematch and resculpt at true 30.5x47.2m scale; bay counts in current model are fragment-scale.
