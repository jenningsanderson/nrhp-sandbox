---
nrhp_ref: '89000415'
nrhp_refs_all:
- '89000415'
name: White--Kellogg House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 19000 S. Central Point Rd.
gers_id: ce53131d-5e47-4bdc-b3ad-661903f9edc2
status: held
publishable: false
held_reason: Footprint 331m2 diamond bbox26x26m vs 30x36ft (100m2) house; merges additions/outbuildings,
  needs rematch
lon: -122.6114716
lat: 45.3311787
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000415
quality:
  verdict: held
  held_reason: Footprint 331m2 diamond bbox26x26m vs 30x36ft (100m2) house; merges additions/outbuildings,
    needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 331m2 diamond bbox26x26m vs 30x36ft (100m2)
    house; merges additions/outbuildings, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/89000415.py
model_file: models/oregon/clackamas/models-by-gers/ce53131d-5e47-4bdc-b3ad-661903f9edc2.gltf
index: models/oregon/clackamas/index.yaml
---

# 89000415 — White--Kellogg House

19000 S. Central Point Rd., Oregon City, Clackamas County, Oregon.

Status **held** — held: Footprint 331m2 diamond bbox26x26m vs 30x36ft (100m2) house; merges additions/outbuildings, needs rematch. GERS `ce53131d-5e47-4bdc-b3ad-661903f9edc2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000415.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 331m2 diamond bbox26x26m vs 30x36ft (100m2) house; merges additions/outbuildings, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 331m2 diamond bbox26x26m vs 30x36ft (100m2) house; merges additions/outbuildings, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000415 — White--Kellogg House (Oregon City)**

Verdict: HELD — Footprint 331m2 diamond bbox26x26m vs 30x36ft (100m2) house; merges additions/outbuildings, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st weatherboard Judge White house 30x36ft, long low porch columns, gable roof; historic photo long veranda

Model: bespoke `pipeline/manual/89000415.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 331 m2, GERS `ce53131d-5e47-4bdc-b3ad-661903f9edc2`).
Eave 3.8 m, total 6.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx,b.cy,7.4); gablet(b,FRONT,t=0.5,w=2.4,h0=3.6,h=6.4)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/89000415.py`; packet `models/oregon/by-gers/ce53131d-5e47-4bdc-b3ad-661903f9edc2/model.gltf` +
`metadata.json` (82090 bytes, sha256 78e4942da5e7…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; invented front gablet replaced by low shed dormer, azimuth to long porch front. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
