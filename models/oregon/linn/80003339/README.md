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
lon: -123.102231
lat: 44.6326393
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
