---
nrhp_ref: '89000107'
nrhp_refs_all:
- '89000107'
name: Raabe, Capt. George, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1506--08 SE Taylor
gers_id: d1caeff0-1dd5-4fa4-b028-dc41d92390d7
status: finished
publishable: true
held_reason: null
lon: -122.6501944
lat: 45.514869499999996
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000107
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: eave/total lowered to 1.5-storey bellcast form in photo
    (was 9.7m ridge), half-tower/dormer rescaled, azimuth to north front'
sculpt: sculpt.py
source_script: pipeline/manual/89000107.py
model_file: models/oregon/multnomah/models-by-gers/d1caeff0-1dd5-4fa4-b028-dc41d92390d7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6501944
  lat: 45.514869499999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d4916d2a9ca95ec0b4be92f5e5c146401553e9279ca95ec0b8e52329e9c14640092ccab69da95ec07724a82be9c14640c76a4eb99da95ec073fd16f8e5c14640d4916d2a9ca95ec0b4be92f5e5c14640
  bbox:
  - -122.6502517
  - 45.5148303
  - -122.650156
  - 45.5149283
  index_anchor_offset_m: 1.31
---

# 89000107 — Raabe, Capt. George, House

1506--08 SE Taylor, Portland, Multnomah County, Oregon.

Status **finished**. GERS `d1caeff0-1dd5-4fa4-b028-dc41d92390d7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000107.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: eave/total lowered to 1.5-storey bellcast form in photo (was 9.7m ridge), half-tower/dormer rescaled, azimuth to north front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000107 — Raabe, Capt. George, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5-story Shingle/Craftsman duplex, bellcast gable E-W, inset porches Tuscan columns, north hip dormer+polygonal half-tower pyramidal roof, south gable dormer, patterned shingle gable ends; photo north/west

Model: bespoke `pipeline/manual/89000107.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 81 m2, GERS `d1caeff0-1dd5-4fa4-b028-dc41d92390d7`).
Eave 4.6 m, total/ridge 9.7 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
dormer(b,b.cx+1.5,b.cy+2.6,5.2,w=1.8,d=1.4,h=1.3,yaw=3.14159); chimney_at(b,b.cx+2,b.cy,10.0). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000107.py`; packet `models/oregon/by-gers/d1caeff0-1dd5-4fa4-b028-dc41d92390d7/model.gltf` +
`metadata.json` (81828 bytes, sha256 7dffc9addd72…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: eave/total lowered to 1.5-storey bellcast form in photo (was 9.7m ridge), half-tower/dormer rescaled, azimuth to north front.

Render3: render3. Verdict: publishable.
