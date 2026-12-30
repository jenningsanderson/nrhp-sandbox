---
nrhp_ref: '84003103'
nrhp_refs_all:
- '84003103'
name: Fanno, Augustus, Farmhouse
state: oregon
county: Washington
county_slug: washington
city: Beaverton
address: 8385 SW Hall Boulevard
gers_id: 44583b6d-0c11-45b9-ac14-8f5911dd35cd
status: finished
publishable: true
held_reason: null
lon: -122.79323374
lat: 45.458882089999996
eave_height_m: 4.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003103.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003103.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003103
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: porch reduced to photo deck scale (later removed, noted),
    central front gable retained, azimuth to front; Sec7 78x50ft dims inconsistent with photo/footprint
    scale, flagged not demoted'
sculpt: sculpt.py
source_script: pipeline/manual/84003103.py
model_file: models/oregon/washington/models-by-gers/44583b6d-0c11-45b9-ac14-8f5911dd35cd.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.79323374
  lat: 45.458882089999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000c06e2244c3b25ec0cf79d7eabcba4640e35b0eaac3b25ec02daaea8abeba4640f492b53cc5b25ec03ace6dc2bdba4640549bee2bc5b25ec03a72497abdba464030ab668cc5b25ec04049264cbdba464024175234c5b25ec0b8f589f2bbba46404807dad3c4b25ec0051d0824bcba4640b3bdcc66c4b25ec0be00b15bbaba4640a28625d4c2b25ec0ca1efc1fbbba4640c06e2244c3b25ec0cf79d7eabcba4640
  bbox:
  - -122.7933074
  - 45.4588122
  - -122.7931414
  - 45.4589399
  index_anchor_offset_m: 0.55
---

# 84003103 — Fanno, Augustus, Farmhouse

8385 SW Hall Boulevard, Beaverton, Washington County, Oregon.

Status **finished**. GERS `44583b6d-0c11-45b9-ac14-8f5911dd35cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003103.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: porch reduced to photo deck scale (later removed, noted), central front gable retained, azimuth to front; Sec7 78x50ft dims inconsistent with photo/footprint scale, flagged not demoted

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003103 — Fanno, Augustus, Farmhouse (Beaverton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5-story farmhouse steep gable asphalt over cedar, central front gable, rear ell, clapboard wide frieze boxed cornice returns, 6/6 windows, porch deck (later removed); photo front/side; nomination dims OCR 78x50ft treated as suspect vs footprint/photo scale

Model: bespoke `pipeline/manual/84003103.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 106 m2, GERS `44583b6d-0c11-45b9-ac14-8f5911dd35cd`).
Eave 4.4 m, total/ridge 7.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=2.8,h0=4.2,h=7.9); chimney_at(b,b.cx+2,b.cy-2,8.4). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84003103.py`; packet `models/oregon/by-gers/44583b6d-0c11-45b9-ac14-8f5911dd35cd/model.gltf` +
`metadata.json` (83964 bytes, sha256 33ae983da918…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: porch reduced to photo deck scale (later removed, noted), central front gable retained, azimuth to front; Sec7 78x50ft dims inconsistent with photo/footprint scale, flagged not demoted.

Render3: render3. Verdict: publishable.
