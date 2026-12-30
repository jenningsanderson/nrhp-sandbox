---
nrhp_ref: '00001611'
nrhp_refs_all:
- '00001611'
name: Lundwall, Charles, Building
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 123-125 W. Main St.
gers_id: c9a5dfed-a776-420a-9abe-88acf0a486dd
status: finished
publishable: true
held_reason: null
lon: -111.03950964
lat: 45.679573
eave_height_m: 5.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001611.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001611.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001611
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Footprint 6.66x42.64m: width slightly narrower than original 24ft (7.32m, party
    walls) and depth exceeds documented 50+45+16ft additions (33.8m) before the concrete garage to the
    alley. Modeled as 29m two-storey front block (50+45ft) + 13.6m one-storey garage rear absorbing the
    extra depth; join is provisional/low-confidence in manifest and Overture name is a later tenant.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00001611.py
model_file: models/montana/gallatin/models-by-gers/c9a5dfed-a776-420a-9abe-88acf0a486dd.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03950964
  lat: 45.679573
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000050000005b2f3ce587c25bc0cf24fb31f7d6464086e2337e86c25bc0a5a54d30f7d646403e05c07886c25bc01017cad303d746401452c8df87c25bc03a9677d503d746405b2f3ce587c25bc0cf24fb31f7d64640
  bbox:
  - -111.0395444
  - 45.6794186
  - -111.0394575
  - 45.6798045
  index_anchor_offset_m: 4.32
---

# 00001611 — Lundwall, Charles, Building

123-125 W. Main St., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `c9a5dfed-a776-420a-9abe-88acf0a486dd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001611.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The Charles Lundwall Building is an attached two-part masonry commercial block in the Early Twentieth Century Commercial Style
- The two-story building has a rectangular plan and a flat roof
- features decorative wooden trim with raised wooden panels and two centrally-located storefront windows that are framed on either side by matching wood and glass paneled doors
- features a central transomed fixed window, with 1/2 double-hung windows on either side, all with a continuous sandstone window sill
- The bearing wall construction is finished in creamy gold brick with three white diamond patterns and terra cotta detailing inset into the corbelled cornice
- In March of 1905, the original 24' x 50' two story brick building was constructed on this site

## Footprint mismatch

Footprint 6.66x42.64m: width slightly narrower than original 24ft (7.32m, party walls) and depth exceeds documented 50+45+16ft additions (33.8m) before the concrete garage to the alley. Modeled as 29m two-storey front block (50+45ft) + 13.6m one-storey garage rear absorbing the extra depth; join is provisional/low-confidence in manifest and Overture name is a later tenant.

## Gaps

- Terra-cotta spiral/egg-and-dart bands represented as stacked trim strips, not carved ornament
- Sign lettering not modeled; projecting sign is a plain panel
- Side-wall windows sparse and inferred (abutted east/west party walls)
- Height 8.0m parapet by front-photo proportion; Overture area-default 5.0m rejected
- Interior Photos pp.7-13 viewed but not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
