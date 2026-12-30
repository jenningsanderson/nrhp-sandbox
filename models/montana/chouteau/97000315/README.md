---
nrhp_ref: '97000315'
nrhp_refs_all:
- '97000315'
name: Virgelle Mercantile and Virgelle State Bank
state: montana
county: Chouteau
county_slug: chouteau
city: Virgelle
address: Co. Rd. 430, approximately 6.3 mi. S of US 87
gers_id: f4ce56cd-7660-4a2a-aebf-f0d71ddfc257
status: finished
publishable: true
held_reason: null
lon: -110.2493554
lat: 48.0148034
eave_height_m: 9.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000315
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture rectangle is 12.1m E-W x 19.9m N-S, but photo p.3 west facade is
    the short ~12m end (3 upper windows) and pp.7/21 long sides are ~20m, so footprint axes appear transposed.
    Model keeps 12.1x19.9m dimensions/centroid but orients depth E-W with facade west; it therefore extends
    beyond the polygon E-W and leaves N-S polygon area empty. Footprint needs correction/rejoin review.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97000315.py
model_file: models/montana/chouteau/models-by-gers/f4ce56cd-7660-4a2a-aebf-f0d71ddfc257.gltf
index: models/montana/chouteau/index.yaml
anchor:
  lon: -110.2493387
  lat: 48.0148212
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000f4932012f48f5bc0543a58ffe701484017612fb9f68f5bc089f1f510e80148406a7693cef68f5bc0b6e4a727e201484048a98427f48f5bc015ede016e2014840f4932012f48f5bc0543a58ffe7014840
  bbox:
  - -110.2494389
  - 48.0147122
  - -110.2492719
  - 48.0148946
  index_anchor_offset_m: 2.33
---

# 97000315 — Virgelle Mercantile and Virgelle State Bank

Co. Rd. 430, approximately 6.3 mi. S of US 87, Virgelle, Chouteau County, Montana.

Status **finished**. GERS `f4ce56cd-7660-4a2a-aebf-f0d71ddfc257`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000315.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- blocky two-story store building, symmetrical in design
- clad with pressed tin, painted gray and patterned after rough-faced cut stone
- primary facade faces to the west
- paired 3/4 glass wooden doors enframed with engaged turned columns
- large fixed glass panels with beaded amber glass transoms
- wooden porch added across the building front, shed roof, turned wooden columns, trimmed with lattice

## Footprint mismatch

MAJOR: Overture rectangle is 12.1m E-W x 19.9m N-S, but photo p.3 west facade is the short ~12m end (3 upper windows) and pp.7/21 long sides are ~20m, so footprint axes appear transposed. Model keeps 12.1x19.9m dimensions/centroid but orients depth E-W with facade west; it therefore extends beyond the polygon E-W and leaves N-S polygon area empty. Footprint needs correction/rejoin review.

## Gaps

- State Bank, icehouse and barn are contributing parts of the nomination but are NOT modeled: matched footprint is the Mercantile only (OSM name Virgelle Mercantile); bank stands separately to the south
- Sign lettering omitted by rule: blank name band and blank crowning sign panel
- Text vs photo captions conflict on which side has garage vs octagonal porch (captions appear N/S-swapped); modeled per text: octagonal south, garage/porch north
- Side window counts/positions approximate: text says singly and in pairs, photos partly obscured
- Interior pressed-tin ceiling (p.23) not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
