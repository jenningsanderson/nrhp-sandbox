---
nrhp_ref: 05001539
nrhp_refs_all:
- 05001539
name: Lewthwaite, Alexander and Cornelia, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1715 SE Montgomery Dr.
gers_id: eb87849c-bd73-434f-b77c-afdfc8d1533c
status: held
publishable: false
held_reason: Footprint 573m2 bbox25x36m vs 2st French Renaissance house+1st garage wing/greenhouse terrace
  in Sec7/photo; merges terrace/greenhouse/drive, needs rematch
lon: -122.6965553
lat: 45.5169631
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001539.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001539.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001539
quality:
  verdict: held
  held_reason: Footprint 573m2 bbox25x36m vs 2st French Renaissance house+1st garage wing/greenhouse terrace
    in Sec7/photo; merges terrace/greenhouse/drive, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/05001539.py
model_file: models/oregon/multnomah/models-by-gers/eb87849c-bd73-434f-b77c-afdfc8d1533c.gltf
index: models/oregon/multnomah/index.yaml
---

# 05001539 — Lewthwaite, Alexander and Cornelia, House

1715 SE Montgomery Dr., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 573m2 bbox25x36m vs 2st French Renaissance house+1st garage wing/greenhouse terrace in Sec7/photo; merges terrace/greenhouse/drive, needs rematch. GERS `eb87849c-bd73-434f-b77c-afdfc8d1533c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001539.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001539 — Lewthwaite, Alexander and Cornelia, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: French Renaissance 2st soft-white plaster, steep slate hip roof, formal west facade arched entry balcony pediment; photo entry + steep roof

Model: bespoke `pipeline/manual/05001539.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 573 m2, GERS `eb87849c-bd73-434f-b77c-afdfc8d1533c`).
Eave 6.8 m, total 11.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.5,w=4.2,h0=6.6,h=10.6); chimney_at(b,b.cx-5,b.cy,11.8)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/05001539.py`; packet `models/oregon/by-gers/eb87849c-bd73-434f-b77c-afdfc8d1533c/model.gltf` +
`metadata.json` (315054 bytes, sha256 cff5e1d23938…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: DEMOTED by reviewer; entry arch narrowed to pavilion scale, trim bay slab replaced by balcony band, azimuth to west front. Regenerated bespoke script; render3: render3. Verdict: HELD (demoted by reviewer, footprint contradicts nomination).
