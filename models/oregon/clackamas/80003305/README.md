---
nrhp_ref: '80003305'
nrhp_refs_all:
- '80003305'
name: Foster, Philip, Farm
state: oregon
county: Clackamas
county_slug: clackamas
city: Eagle Creek
address: Off OR 211
gers_id: 28b9789f-d75d-4e89-a76b-19b875378175
status: held
publishable: false
held_reason: Farm with 5 contributing buildings on single 153m2 footprint vs T house ~57m2; merges farm
  complex, needs split/rematch
lon: -122.3554441
lat: 45.3584654
eave_height_m: 5.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003305
quality:
  verdict: held
  held_reason: Farm with 5 contributing buildings on single 153m2 footprint vs T house ~57m2; merges farm
    complex, needs split/rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Farm with 5 contributing buildings on single 153m2
    footprint vs T house ~57m2; merges farm complex, needs split/rematch'
sculpt: sculpt.py
source_script: pipeline/manual/80003305.py
model_file: models/oregon/clackamas/models-by-gers/28b9789f-d75d-4e89-a76b-19b875378175.gltf
index: models/oregon/clackamas/index.yaml
---

# 80003305 — Foster, Philip, Farm

Off OR 211, Eagle Creek, Clackamas County, Oregon.

Status **held** — held: Farm with 5 contributing buildings on single 153m2 footprint vs T house ~57m2; merges farm complex, needs split/rematch. GERS `28b9789f-d75d-4e89-a76b-19b875378175`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003305.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Farm with 5 contributing buildings on single 153m2 footprint vs T house ~57m2; merges farm complex, needs split/rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Farm with 5 contributing buildings on single 153m2 footprint vs T house ~57m2; merges farm complex, needs split/rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003305 — Foster, Philip, Farm (Eagle Creek)**

Verdict: HELD — Farm with 5 contributing buildings on single 153m2 footprint vs T house ~57m2; merges farm complex, needs split/rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Philip Foster Farm: T-plan house 2st 17x19ft block+1st 14x24ft wing, novelty siding gable roof, hip front porch, 2 brick chimneys, 5 contributing farm buildings; photo T house porch

Model: bespoke `pipeline/manual/80003305.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 153 m2, GERS `28b9789f-d75d-4e89-a76b-19b875378175`).
Eave 5.8 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx-3,b.cy,9.2); chimney_at(b,b.cx+3,b.cy,9.2); gablet(b,FRONT,t=0.7,w=3.0,h0=5.4,h=8.4)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/80003305.py`; packet `models/oregon/by-gers/28b9789f-d75d-4e89-a76b-19b875378175/model.gltf` +
`metadata.json` (109606 bytes, sha256 66087c629756…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed (5-building farm, one footprint); porch narrowed, azimuth to house front. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
