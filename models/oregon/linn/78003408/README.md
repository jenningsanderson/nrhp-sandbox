---
nrhp_ref: '78003408'
nrhp_refs_all:
- '78003408'
name: Brown, John and Amelia, Farmhouse
state: oregon
county: Linn
county_slug: linn
city: Brownsville
address: SE of Brownsville on OR 228
gers_id: 7e500810-a307-45bb-b52c-528dcf07a3e2
status: finished
publishable: true
held_reason: null
lon: -122.96598318181819
lat: 44.382236118181815
eave_height_m: 6.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003408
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
source_script: pipeline/manual/78003408.py
model_file: models/oregon/linn/models-by-gers/7e500810-a307-45bb-b52c-528dcf07a3e2.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.96598318181819
  lat: 44.382236118181815
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000f9d9c875d3bd5ec081502855ec304640c9552c7ed3bd5ec06571ff91e93046401e5abff4d1bd5ec06b76ee87e9304640eebe19ebd1bd5ec0045d56bcec304640b9382a37d1bd5ec01c9f24b8ec304640bf3d192dd1bd5ec03836960bf03046407715527ed2bd5ec008b2f913f03046403554d680d2bd5ec0445a1943ef304640ed2b0fd2d3bd5ec014d67c4bef304640526749dbd3bd5ec0408fac57ec304640f9d9c875d3bd5ec081502855ec304640
  bbox:
  - -122.9660557
  - 44.3821268
  - -122.9658921
  - 44.3823266
  index_anchor_offset_m: 3.07
---

# 78003408 — Brown, John and Amelia, Farmhouse

SE of Brownsville on OR 228, Brownsville, Linn County, Oregon.

Status **finished**. GERS `7e500810-a307-45bb-b52c-528dcf07a3e2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78003408.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78003408 — Brown, John and Amelia, Farmhouse (Brownsville)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Italian Villa 2st cruciform farmhouse, 2st projecting front bay, veranda dentil entablature, polygonal east bay, bracketed cornices; photo north front

Model: bespoke `pipeline/manual/78003408.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 211 m2, GERS `7e500810-a307-45bb-b52c-528dcf07a3e2`).
Eave 6.6 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (band2(b,6.35,6.75,'trim',0.16); chimney_at(b,b.cx,b.cy+2,9.2)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/78003408.py`; packet `models/oregon/by-gers/7e500810-a307-45bb-b52c-528dcf07a3e2/model.gltf` +
`metadata.json` (128371 bytes, sha256 785838502c46…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: 2-story projecting bay glass slab split per story with paneled frieze bands (Sec7). Regenerated bespoke script; render3: render3. Verdict: Publishable.
