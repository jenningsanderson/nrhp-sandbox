---
nrhp_ref: '86002968'
nrhp_refs_all:
- '86002968'
name: Medical Arts Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1020 S.W. Taylor
gers_id: f41a4c57-d427-4332-a0da-e2cfb39ffa6f
status: finished
publishable: true
held_reason: null
lon: -122.68343621
lat: 45.51858288
eave_height_m: 28
total_height_m: 30
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002968.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002968.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002968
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
source_script: pipeline/manual/86002968.py
model_file: models/oregon/multnomah/models-by-gers/f41a4c57-d427-4332-a0da-e2cfb39ffa6f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68343621
  lat: 45.51858288
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a00000064c68091bcab5ec031afc85466c24640904946cec2ab5ec0658808a469c24640425e0f26c5ab5ec0e0dcbaf660c246402bf702b3c2ab5ec0a5828aaa5fc246400fbf51e1beab5ec0c44549a35dc24640b2f33636bbab5ec0017ed7b15bc24640e9b3a8f4b8ab5ec03797d17e5ac24640bfefdfbcb8ab5ec0d16f044e5bc24640379fdf9cb6ab5ec0bb421f2c63c2464064c68091bcab5ec031afc85466c24640
  bbox:
  - -122.683908
  - 45.5183867
  - -122.6830208
  - 45.5188489
  index_anchor_offset_m: 4.44
---

# 86002968 — Medical Arts Building

1020 S.W. Taylor, Portland, Multnomah County, Oregon.

Status **finished**. GERS `f41a4c57-d427-4332-a0da-e2cfb39ffa6f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002968.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002968 — Medical Arts Building (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1925 8st Italian Renaissance Medical Arts, sand-gray glazed brick, cast-stone quoins/trim, base+5st shaft+classical cornice, ground storefronts Doric pilasters, central N vaulted portico, many 1/1 sash; U-plan above 2nd floor (court on S, labelled gap); photos viewed

Model: Overture footprint/GERS `f41a4c57-d427-4332-a0da-e2cfb39ffa6f` roots shape/orientation/size; eave 28 m, total 30 m; model bbox approx 69.6 x 51.4 m plan, 28.4 m high. Packet `models/oregon/by-gers/f41a4c57-d427-4332-a0da-e2cfb39ffa6f/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/86002968.py`, render1, render2, `models/oregon/by-gers/f41a4c57-d427-4332-a0da-e2cfb39ffa6f/model.gltf`, `models/oregon/by-gers/f41a4c57-d427-4332-a0da-e2cfb39ffa6f/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: cast-stone belt courses at base/shaft added, vaulted N portico arch strengthened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
