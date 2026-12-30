---
nrhp_ref: '80003339'
nrhp_refs_all:
- '80003339'
name: Chamberlain, George Earle, House
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 208 SE 7th St.
gers_id: 736174df-c41f-42a8-b85d-5fc57dbeb273
status: finished
publishable: true
held_reason: null
lon: -123.10222803333333
lat: 44.63266243809524
eave_height_m: 7.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003339
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003339.py
model_file: models/oregon/linn/models-by-gers/736174df-c41f-42a8-b85d-5fc57dbeb273.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.10222803333333
  lat: 44.63266243809524
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000f57700d589c65ec087b47c13f950464001b0f0e489c65ec0e5a210b7f95046409613a39d89c65ec0c85b53c5f9504640c5dc5acb89c65ec032f26899fb5046409cb9d1118ac65ec0e5f8fc8bfb50464084bc1e4c8ac65ec0430f6be0fd504640f5b97fd18ac65ec03ddc69c6fd50464006e055c58ac65ec073dbbe47fd5046407193ac1e8bc65ec03d242136fd504640e2efcd258bc65ec066fff27ffd504640714bf5ae8bc65ec0cc0c1b65fd50464000efd3a78bc65ec06170cd1dfd50464035fff9c78cc65ec0d88cc2e4fc5046405318a5958cc65ec04a4edce0fa5046405fdd674b8cc65ec0c1c6f5effa504640b8b29f208cc65ec0b0613c39f95046407d3eca888bc65ec09e526f57f950464077f4bf5c8bc65ec06a73f794f750464060b829d489c65ec07b0cfbe2f7504640ef891af189c65ec00a37740ef9504640f57700d589c65ec087b47c13f9504640
  bbox:
  - -123.1023426
  - 44.6325556
  - -123.1021494
  - 44.6327477
  index_anchor_offset_m: 2.57
---

# 80003339 — Chamberlain, George Earle, House

208 SE 7th St., Albany, Linn County, Oregon.

Status **finished**. GERS `736174df-c41f-42a8-b85d-5fc57dbeb273`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003339.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003339 — Chamberlain, George Earle, House (Albany)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Eastlake 2.5st 56x37ft nearly 60ft high, hip+gable roofs, 2st slant front bay eagle pediment, wall dormer, wrap porch turned posts, side bays; photo front bay/porch

Model: bespoke `pipeline/manual/80003339.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 211 m2, GERS `736174df-c41f-42a8-b85d-5fc57dbeb273`).
Eave 7.2 m, total 12.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.42,w=3.4,h0=7.0,h=11.6); chimney_at(b,b.cx+3,b.cy,13.0)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003339.py`; packet `models/oregon/by-gers/736174df-c41f-42a8-b85d-5fc57dbeb273/model.gltf` +
`metadata.json` (122176 bytes, sha256 907df21232de…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: 2-story slant bay glass slab split into paneled stories (Sec7 cornice/pediment), wall dormer reduced. Regenerated bespoke script; render3: render3. Verdict: Publishable.
