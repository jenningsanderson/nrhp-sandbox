---
nrhp_ref: '86002781'
nrhp_refs_all:
- '86002781'
name: Thayer House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 109 Jefferson St.
gers_id: ffde5631-d9a1-44e3-bec4-2bd594e85836
status: finished
publishable: true
held_reason: null
lon: -115.3493012
lat: 47.59672637142857
eave_height_m: 3.55
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002781.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002781.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002781
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 19.6x14.6m/176m2 L-shape includes encircling porch + pantry; indep review
    insets stone core ~1.6m inside polygon. SE notch vs square-plan text unresolved (held). Overture h4.43
    vs ridge 6.35/chimney 7.5.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002781.py
model_file: models/montana/sanders/models-by-gers/ffde5631-d9a1-44e3-bec4-2bd594e85836.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.3493012
  lat: 47.59672637142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000008bf7883d59d65cc09e4319aa62cc4740eede9bf05cd65cc0fdbbe3b963cc4740a1b481855dd65cc0edd22b0a60cc4740b9162d405bd65cc03ae63c635fcc4740a87d29f25ad65cc0aaaf535161cc47402c346b8459d65cc0fe2378e860cc47408bf7883d59d65cc09e4319aa62cc4740
  bbox:
  - -115.3494581
  - 47.596661
  - -115.3491968
  - 47.5967934
  index_anchor_offset_m: 12.68
---

# 86002781 — Thayer House

109 Jefferson St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `ffde5631-d9a1-44e3-bec4-2bd594e85836`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002781.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 19.6x14.6m/176m2 L-shape includes encircling porch + pantry; indep review insets stone core ~1.6m inside polygon. SE notch vs square-plan text unresolved (held). Overture h4.43 vs ridge 6.35/chimney 7.5.

## Gaps

- Round columns as square posts; stone texture flat color
- Primary facade taken as east edge e5 (dormer above entrance); south photo view shows dormer obliquely - orientation labeled inferred
- Indep review: stone core inset from porch-inclusive polygon, columns at polygon edge; SE footprint notch held - no posts/rails on notch edges, hip roof still spans it as porch roof

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002781 Thayer House — manual review**

Sources read/viewed: Text + Photo p1 looking north. Nomination text canonical; accepted Overture footprint roots plan/size (see metadata footprintMismatch).

Renders: render1 (iteration 1), render2 (iteration 2, final). Compared render vs nomination photo(s); largest discrepancies fixed:

- Iter1 porch columns invisible -> iter2 bolder encircling columns+balustrade, hip roof, dormer, NE brick chimney, west pantry.

Remaining gaps/inference: Stone core smaller than footprint (porch-inclusive polygon) flagged; round columns square.

Script: pipeline/manual/86002781.py (bespoke; shared _batch2_builder primitives + _finish_st packet writer). No generic generator, no photo textures.

### Independent review (2026-12-24, not sculptor) — fixed

Read nomination text cache + viewed photo pages (pdftoppm; 100002299 substitute Text pp25-26) vs render2, script, metadata. Render3: render3 (viewed vs photo).

Fixed largest discrepancies: Stone walls followed porch-inclusive polygon with columns outside it - stone core now inset ~1.6m, columns at polygon edge, openings on core walls, balustrade only slope sides, pantry pulled onto footprint. Bowtie openings fixed.

Remaining gaps: HELD: SE footprint notch vs square-plan/encircling-porch text unresolved - no posts on notch edges, hip roof spans notch; primary-facade orientation (east e5 vs south photo dormer, looking north) inferred; round columns square.
