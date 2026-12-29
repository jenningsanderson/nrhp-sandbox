---
nrhp_ref: '82003163'
nrhp_refs_all:
- '82003163'
name: St. Leo's Catholic Church
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 124 W. Broadway
gers_id: 8f65c471-81cf-40a0-84f1-2bfd46f395dd
status: finished
publishable: true
held_reason: null
lon: -109.4258367
lat: 47.0670413
eave_height_m: 8.51
total_height_m: 29.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003163
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint is a rotated roman-cross polygon 42x22m; volumes fitted to it (facade
    SE u~24, tower SW corner, transept u-6..4, apse to u-16) but internal volume boundaries are interpretation,
    and NE facade side bay/sacristy extents are approximate. Overture ML height 8.51m / manifest total
    11.71m are main-block only; campanile 95ft=29.0m from text overrides. Join confidence medium/provisional
    in mani…
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003163.py
model_file: models/montana/fergus/models-by-gers/8f65c471-81cf-40a0-84f1-2bfd46f395dd.gltf
index: models/montana/fergus/index.yaml
---

# 82003163 — St. Leo's Catholic Church

124 W. Broadway, Lewistown, Fergus County, Montana.

Status **finished**. GERS `8f65c471-81cf-40a0-84f1-2bfd46f395dd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003163.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- roman cross plan building located at the corner of Broadway and Second Avenue North
- 95-foot campanile or bell tower to the left of the entry and incorporated into the building facade
- blind arcading, rose windows and exterior buttressing
- basket weave, diagonal, and vertical bonding patterns
- case terracotta of a more decorative nature near the entry doors and the upper portion of the campanile
- small dentil mouldings and large dentil cornices appear in the low-pitched gable ends

## Footprint mismatch

Footprint is a rotated roman-cross polygon 42x22m; volumes fitted to it (facade SE u~24, tower SW corner, transept u-6..4, apse to u-16) but internal volume boundaries are interpretation, and NE facade side bay/sacristy extents are approximate. Overture ML height 8.51m / manifest total 11.71m are main-block only; campanile 95ft=29.0m from text overrides. Join confidence medium/provisional in manifest, but OSM polygon is named Saint Leo Catholic Church and cross plan matches nomination.

## Gaps

- Patterned brickwork (basket weave/diagonal) not modeled beyond plain brick texture; blind arcading simplified to small arch bands.
- Terra-cotta ornament (shield, capitals) simplified to trim panels.
- Belfry openings are dark recesses, not truly open with bell.
- Sacristy/apse internal division and rear entrances approximate; Second Ave entrance placement inferred on NE rear.
- Brick color inferred from B&W photos + vitrified brick description.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
