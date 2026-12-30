---
nrhp_ref: '89000122'
nrhp_refs_all:
- '89000122'
name: Kershaw, Dr. Andrew, House
state: oregon
county: Yamhill
county_slug: yamhill
city: Willamina
address: 472 E. Main St.
gers_id: 32aa6f02-4add-4670-8e30-88e2ac0d7b81
status: finished
publishable: true
held_reason: null
lon: -123.4815496
lat: 45.0804214
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000122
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
source_script: pipeline/manual/89000122.py
model_file: models/oregon/yamhill/models-by-gers/32aa6f02-4add-4670-8e30-88e2ac0d7b81.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.4815496
  lat: 45.0804214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005f7afb73d1de5ec0494739984d8a464005fbaf73d3de5ec0cd599f724c8a4640be688f17d2de5ec09ab4a9ba478a464019e8da17d0de5ec016a243e0488a46405f7afb73d1de5ec0494739984d8a4640
  bbox:
  - -123.481656
  - 45.080314
  - -123.481451
  - 45.080493
  index_anchor_offset_m: 2.0
---

# 89000122 — Kershaw, Dr. Andrew, House

472 E. Main St., Willamina, Yamhill County, Oregon.

Status **finished**. GERS `32aa6f02-4add-4670-8e30-88e2ac0d7b81`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000122.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000122 — Kershaw, Dr. Andrew, House (Willamina)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival 2st hip-roof rectangular volume, 1.5st rear gabled wing, drop siding, wrap porch square posts+balustrade, hip dormers, oval leaded window, polygonal bay; photo front/side

Model: bespoke `pipeline/manual/89000122.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 179 m2, GERS `32aa6f02-4add-4670-8e30-88e2ac0d7b81`).
Eave 6.4 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.5,w=2.0,h0=6.2,h=8.6); chimney_at(b,b.cx,b.cy,9.8)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000122.py`; packet `models/oregon/by-gers/32aa6f02-4add-4670-8e30-88e2ac0d7b81/model.gltf` +
`metadata.json` (107745 bytes, sha256 970a325f51c4…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: bay glass slab split per story; bilateral hip dormers + oval window (Sec7 SE facade), azimuth to facade. Regenerated bespoke script; render3: render3. Verdict: Publishable.
