---
nrhp_ref: '88001156'
nrhp_refs_all:
- '88001156'
name: Briedwell School
state: oregon
county: Yamhill
county_slug: yamhill
city: Amity
address: 11935 SW Bellevue Hwy.
gers_id: dcd224a6-6dec-4203-a247-37ebbd200bae
status: finished
publishable: true
held_reason: null
lon: -123.23789921111113
lat: 45.11319944444445
eave_height_m: 5.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001156
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint T-shape 11.4x14.9m = school+ south ell, matches 34x32ft + ell; horse shed
    excluded
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/88001156.py
model_file: models/oregon/yamhill/models-by-gers/dcd224a6-6dec-4203-a247-37ebbd200bae.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.23789921111113
  lat: 45.11319944444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000029cb10c73acf5ec08f47bab07f8e4640d0c7c6cd3acf5ec0ea5674907c8e46403018b72c3acf5ec02b18f08d7c8e4640ee563b2f3acf5ec07f78a74c7b8e4640fb07910c39cf5ec097ba75487b8e46403cc90c0a39cf5ec0a895f8927c8e4640a235f57038cf5ec0ea5674907c8e464090f8156b38cf5ec02a0c80a77f8e464029cb10c73acf5ec08f47bab07f8e4640
  bbox:
  - -123.2379641
  - 45.1131373
  - -123.2378185
  - 45.1132718
  index_anchor_offset_m: 2.75
---

# 88001156 — Briedwell School

11935 SW Bellevue Hwy., Amity, Yamhill County, Oregon.

Status **finished**. GERS `dcd224a6-6dec-4203-a247-37ebbd200bae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001156.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint T-shape 11.4x14.9m = school+ south ell, matches 34x32ft + ell; horse shed excluded

## Gaps

- Render1 fix: AZ to north/west, belfry moved onto cross-gable ridge with base (was floating at eave); belfry modeled in original pyramidal-roof form (roof gone at nomination); scrollsawn work/title panel not modeled
- Contributing horse shed-garage 50ft west is separate building not in this footprint, not modeled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001156 Briedwell School (Amity) — manual review**

GERS: dcd224a6-6dec-4203-a247-37ebbd200bae

### Evidence (nomination text read + photos viewed)
- Text: 1-story frame L-plan, primary gable E-W + north cross gable, recessed porch dual entries, paired sash, bull's-eye, west 5-window bank, south 14x14 ell, belfry originally low pyramidal roof
- Photos viewed: gabled schoolhouse, front cross gable with arched porch entry, paired windows, belfry remnant

### Gaps / simplifications
- Render1 fix: AZ to north/west, belfry moved onto cross-gable ridge with base (was floating at eave); belfry modeled in original pyramidal-roof form (roof gone at nomination); scrollsawn work/title panel not modeled
- Contributing horse shed-garage 50ft west is separate building not in this footprint, not modeled

### Footprint
Footprint T-shape 11.4x14.9m = school+ south ell, matches 34x32ft + ell; horse shed excluded

### Iteration
Render1 viewed against photos, largest discrepancies fixed, render2 viewed. Renders: render1, render2. Eave 5.0 m, total 9.0 m, 381 triangles, 59999 bytes. Held: False.

### Independent review (render3, reviewer did not sculpt) — FIXED publishable
Cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed. East windows removed (moved west 1940, opening filled per text), west bank 5+separate=6, belfry lowered (low pyramidal original), south ell lowered 4.2/6.0->3.7/5.4m. Footprint T 143m2 = 34x32ft school + south ell; horse shed separate/excluded — stands. Iterations: 3. Output: 59999 bytes, 381 tris, eave 5.0m total 9.0m. Held: False.
