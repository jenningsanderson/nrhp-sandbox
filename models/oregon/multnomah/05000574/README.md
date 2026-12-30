---
nrhp_ref: '05000574'
nrhp_refs_all:
- '05000574'
name: Pfunder, Louis, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2211 SW Vista Ave.
gers_id: ab6ab669-f03a-4ba5-adfa-ede7b2c904ee
status: held
publishable: false
held_reason: 'Latest Overture 2026-12-16.0 unchanged: ab6ab669 contains 2211 SW Vista Ave but elongated
  diagonal 273m2 vs roughly square ~129m2 plan; polygon does not articulate main house vs garage/patio/adjacent
  mass, delineation would be invented, footprint-fit 2/5 <2.5. Held pending footprint split/redraw.'
lon: -122.6984166
lat: 45.5111581
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000574
quality:
  verdict: held
  held_reason: 'Latest Overture 2026-12-16.0 unchanged: ab6ab669 contains 2211 SW Vista Ave but elongated
    diagonal 273m2 vs roughly square ~129m2 plan; polygon does not articulate main house vs garage/patio/adjacent
    mass, delineation would be invented, footprint-fit 2/5 <2.5. Held pending footprint split/redraw.'
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/05000574.py
model_file: models/oregon/multnomah/models-by-gers/ab6ab669-f03a-4ba5-adfa-ede7b2c904ee.gltf
index: models/oregon/multnomah/index.yaml
---

# 05000574 — Pfunder, Louis, House

2211 SW Vista Ave., Portland, Multnomah County, Oregon.

Status **held** — held: Latest Overture 2026-12-16.0 unchanged: ab6ab669 contains 2211 SW Vista Ave but elongated diagonal 273m2 vs roughly square ~129m2 plan; polygon does not articulate main house vs garage/patio/adjacent mass, delineation would be invented, footprint-fit 2/5 <2.5. Held pending footprint split/redraw.. GERS `ab6ab669-f03a-4ba5-adfa-ede7b2c904ee`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000574.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000574 — Pfunder, Louis, House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Craftsman foursquare 1906 Schacht, 2.5st wood shingle square plan concrete, hipped roof wide eaves scroll rafters, east entry hip porch scroll brackets offset south Dutch door green bubble sidelight Povey glass, 4 2nd windows diamond lights, hip dormers all facades front 4-part casement, north wraparound porch NW 2st bay. Photos east porch/dormer/eaves

Model: bespoke `pipeline/manual/05000574.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 273 m2, GERS `ab6ab669-f03a-4ba5-adfa-ede7b2c904ee`).
Eave 6.8 m, total 9.8 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: hip scaled 0.78 and hip dormers reseated outward/up.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/05000574.py`; packet `models/oregon/by-gers/ab6ab669-f03a-4ba5-adfa-ede7b2c904ee/model.gltf` +
`metadata.json` (127764 bytes, sha256 27c556efe7877c69…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/05000574.py`: DEMOTED by reviewer: footprint 273m2/21.1x16.6m elongated vs roughly square foursquare, 2,770 sq ft over two full floors (~129m2 plan) plus porches; merges NW garage/patio or adjacent mass, needs rematch/split. Hip dormers/porch columns added on footprint. Regenerated; render3 viewed (render3). Verdict: HELD — Footprint 273m2/21.1x16.6m elongated vs roughly square foursquare (2770sqft/2 floors, ~129m2 plan + porches); merges NW garage/patio or adjacent mass, needs rematch/split (demoted by independent reviewer).

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/05000574-*.pdf).

Evidence: 2.5st wood-frame foursquare roughly square plan, 2770sqft/2 floors, east front asymmetric hip porch scroll brackets, wood shingles, detached garage Myrtle; photo east primary
Decision: Match: Old ab6ab669 contains 2211 SW Vista, elongated diagonal 273m2/23.3x19.7m bounds vs ~129m2 plan; polygon does not articulate square main lobe vs garage/patio/adjacent mass - delineation would be invented
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.0, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 2.0} mean 2.9. Footprint-fit >=2.5 required to publish.
Result: HELD GERS ab6ab669-f03a-4ba5-adfa-ede7b2c904ee models/oregon/multnomah/models-by-gers/ab6ab669-f03a-4ba5-adfa-ede7b2c904ee.gltf bytes=55615 sha256=fd2eb4ab3cc8baae65932bc90fa49a2ff412784e82a329440fe4043bdb18f777
Gaps: Square main lobe not articulated
Held reason: Latest Overture 2026-12-16.0 unchanged: ab6ab669 contains 2211 SW Vista Ave but elongated diagonal 273m2 vs roughly square ~129m2 plan; polygon does not articulate main house vs garage/patio/adjacent mass, delineation would be invented, footprint-fit 2/5 <2.5. Held pending footprint split/redraw.
