---
nrhp_ref: '88001115'
nrhp_refs_all:
- '88001115'
name: Lucas, Robert and Ruth, House and Mary E. Rose House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 59, 77 Sixth St.
gers_id: f3635a16-d0b9-4263-8750-856c15de67cc
status: finished
publishable: true
held_reason: null
lon: -122.70597147777777
lat: 42.19478311666667
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001115.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001115.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001115
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Listing is pair of houses (2 contributing) on single
    55m2 footprint; one house fragment only, needs split/rematch independentReviewNote: same-agent critical
    judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/88001115.py
model_file: models/oregon/jackson/models-by-gers/f3635a16-d0b9-4263-8750-856c15de67cc.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.70597147777777
  lat: 42.19478311666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000001200000094a69c8a2fad5ec0b0e2f9b1ee184540775fdf982fad5ec02d04de6eee18454071a2a7122fad5ec092e3f32fee184540dcb4beed2ead5ec05c2c561eee184540652838062ead5ec0f261f6b2ed184540b3c57fcb2dad5ec0c2af4797ed184540cbaec5b82cad5ec0ce2fef16ed184540199128b42cad5ec0eca4be2ced1845404e31bdb32cad5ec0eca4be2ced1845403765b84b2cad5ec05669e624ef18454043869f492cad5ec0bba4202eef184540b2bf47582fad5ec07fb4498ff018454065f4ed6e2fad5ec014eae923f018454041d3b77130ad5ec038eede9bf018454017b02eb830ad5ec0d314014eef184540a04e1ebb30ad5ec0f15bbe3fef1845402f826b932fad5ec098a02bb6ee18454094a69c8a2fad5ec0b0e2f9b1ee184540
  bbox:
  - -122.7060993
  - 42.1947354
  - -122.7058281
  - 42.1948428
  index_anchor_offset_m: 1.69
---

# 88001115 — Lucas, Robert and Ruth, House and Mary E. Rose House

59, 77 Sixth St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `f3635a16-d0b9-4263-8750-856c15de67cc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001115.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- 77 polygon oversize 227m2 merges rear mass
- Mirror detailing simplified

## Judge / review summary

Review verdicts: Verdict: HELD — Listing is pair of houses (2 contributing) on single 55m2 footprint; one house fragment only, needs split/rematch independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001115 — Lucas, Robert and Ruth, House and Mary E. Rose House (Ashland)**

Verdict: HELD — Listing is pair of houses (2 contributing) on single 55m2 footprint; one house fragment only, needs split/rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Mirror-image pair 2.5st tri-gabled ell Queen Anne houses, wrap verandas weatherboard shingle gables oriel shed dormer; photo one gabled house porch

Model: bespoke `pipeline/manual/88001115.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 55 m2, GERS `eacb0fb7-7fca-47b7-a4b7-bedb43ced708`).
Eave 6.2 m, total 9.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.5,w=3.2,h0=5.8,h=9.6); chimney_at(b,b.cx,b.cy-2,10.4)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/88001115.py`; packet `models/oregon/by-gers/eacb0fb7-7fca-47b7-a4b7-bedb43ced708/model.gltf` +
`metadata.json` (76989 bytes, sha256 a7ff48b25f0e…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed (pair on one footprint); upper bay kept, azimuth to front. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
