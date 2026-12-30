---
nrhp_ref: '74001709'
nrhp_refs_all:
- '74001709'
name: Pittock Mansion
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3229 NW Pittock Dr.
gers_id: 915870f3-0af2-485c-a546-e94f34b1efc6
status: finished
publishable: true
held_reason: null
lon: -122.71625172972973
lat: 45.52520477027027
eave_height_m: 11
total_height_m: 17
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001709.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001709.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001709
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001709.py
model_file: models/oregon/multnomah/models-by-gers/915870f3-0af2-485c-a546-e94f34b1efc6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.71625172972973
  lat: 45.52520477027027
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000025000000088c9a54d9ad5ec0225bf1683ec34640d2d16009daad5ec07be871ce3ec34640c6c4e6e3daad5ec0ca91297a3bc346402515d742daad5ec03b7b1d273bc346407fa88f1bd9ad5ec0d6879a8d3ac346400e91894ad9ad5ec095e0c3db39c346400e0753ded8ad5ec025fd07a238c34640c7889f5ad8ad5ec0789f3e5d38c346402c932b06d9ad5ec0e4a320d335c34640ea47799cd8ad5ec01aff999c35c34640b5d5f6c0d8ad5ec02c84301235c34640866bff14d8ad5ec08c3045b934c346400f3b9d75d7ad5ec0fd19396634c346401b2e724fd7ad5ec0929158f734c346400f8354e5d6ad5ec0322dfbbf34c34640927b1574d6ad5ec0b5d7cc6b36c346409fb6a1bdd5ad5ec02cc6af0e36c34640511cf631d5ad5ec0d779652838c34640cf54e300d5ad5ec066063b0f38c3464058aeb7cdd4ad5ec01969f34938c34640b79fe7aad4ad5ec0b98ecc7e38c34640f8325184d4ad5ec0a104471339c346408df22785d4ad5ec0b39d4a6139c34640d5cf9b8ad4ad5ec01863bbd639c346405897aebbd4ad5ec089d6e5ef39c3464028b7ed7bd4ad5ec0e21bafe53ac346405738ee39d5ad5ec034fa2c2a3dc34640921ff12bd6ad5ec0cf62ced83cc34640c8ed974fd6ad5ec0051a6cea3cc34640cef28645d6ad5ec081c586133dc34640fda43561d6ad5ec034283f4e3dc3464069137184d6ad5ec0408e41823dc346405d4eaeced6ad5ec040bc53a63dc34640d910d209d7ad5ec0c33e4ba13dc34640d955ed3fd7ad5ec06308008e3dc34640d350fe49d7ad5ec0e75ce5643dc34640088c9a54d9ad5ec0225bf1683ec34640
  bbox:
  - -122.716485
  - 45.5250366
  - -122.716094
  - 45.5253542
  index_anchor_offset_m: 1.39
---

# 74001709 — Pittock Mansion

3229 NW Pittock Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `915870f3-0af2-485c-a546-e94f34b1efc6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001709.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001709 — Pittock Mansion (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: Pittock Mansion French Renaissance/Chateauesque, cut gray sandstone, steep hip roofs, NE front, two turrets with conical roofs, dormers steep hips, centered chimney, columned 1st element; gate lodge/garage excluded; photos/elevation viewed

Model: Overture footprint/GERS `915870f3-0af2-485c-a546-e94f34b1efc6` roots shape/orientation/size; eave 11 m, total 17 m; model bbox approx 31.1 x 35.7 m plan, 17.0 m high. Packet `models/oregon/by-gers/915870f3-0af2-485c-a546-e94f34b1efc6/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/74001709.py`, render1, render2, `models/oregon/by-gers/915870f3-0af2-485c-a546-e94f34b1efc6/model.gltf`, `models/oregon/by-gers/915870f3-0af2-485c-a546-e94f34b1efc6/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: conical turrets enlarged/raised, steep dormers added per NE photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
