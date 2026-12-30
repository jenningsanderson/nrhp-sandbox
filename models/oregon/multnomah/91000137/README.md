---
nrhp_ref: '91000137'
nrhp_refs_all:
- '91000137'
name: Giesy--Failing House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1965 SW. Montgomery Pl.
gers_id: 6869fe23-6b15-4d1e-b305-364c193cc6f4
status: held
publishable: false
held_reason: 'Latest Overture 2026-12-16.0 unchanged: 6869fe23 contains 1965 SW Montgomery Pl but sprawling
  400m2/25.8x27.7m merges house with south terrace/decks/garage; no plan dims in nomination and no articulated
  main-block lobe, footprint-fit 2/5 <2.5. Held pending footprint split/redraw.'
lon: -122.6995036
lat: 45.5135882
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000137
quality:
  verdict: held
  held_reason: 'Latest Overture 2026-12-16.0 unchanged: 6869fe23 contains 1965 SW Montgomery Pl but sprawling
    400m2/25.8x27.7m merges house with south terrace/decks/garage; no plan dims in nomination and no articulated
    main-block lobe, footprint-fit 2/5 <2.5. Held pending footprint split/redraw.'
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-terraces
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 400m2/26x28m sprawling irregular includes
    terraces/decks/garage mass beyond 2.5st house volume in photo; modelled on footprint, needs rematch
    | Verdict: Held for rematch after independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/91000137.py
model_file: models/oregon/multnomah/models-by-gers/6869fe23-6b15-4d1e-b305-364c193cc6f4.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000137 — Giesy--Failing House

1965 SW. Montgomery Pl., Portland, Multnomah County, Oregon.

Status **held** — held: Latest Overture 2026-12-16.0 unchanged: 6869fe23 contains 1965 SW Montgomery Pl but sprawling 400m2/25.8x27.7m merges house with south terrace/decks/garage; no plan dims in nomination and no articulated main-block lobe, footprint-fit 2/5 <2.5. Held pending footprint split/redraw.. GERS `6869fe23-6b15-4d1e-b305-364c193cc6f4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000137.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-terraces

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 400m2/26x28m sprawling irregular includes terraces/decks/garage mass beyond 2.5st house volume in photo; modelled on footprint, needs rematch | Verdict: Held for rematch after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000137 — Giesy--Failing House (Portland)**

Verdict: HELD — Footprint 400m2/26x28m sprawling irregular includes terraces/decks/garage mass beyond 2.5st house volume in photo; modelled on footprint, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st English Cottage brick 1st stucco 2nd, double-gable bellcast roof intersecting east front gable, shed dormers multi-light casements, hooded stained-glass entrance canopy east, balconies; photo east front. Footprint 400m2 sprawling vs house+terraces - see held check

Model: bespoke `pipeline/manual/91000137.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 400 m2, GERS `6869fe23-6b15-4d1e-b305-364c193cc6f4`).
Eave 6.6 m, total 9.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: double-gable roof mass oversize over sprawling held footprint; ridge lowered, held flag retained. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91000137.py`; packet `models/oregon/by-gers/6869fe23-6b15-4d1e-b305-364c193cc6f4/model.gltf` +
`metadata.json` (157471 bytes, sha256 a3b4625e61bc…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held for rematch after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: held house read as a low fan roof; steep double-gable bellcast form, intersecting east front gable, brick lower/stucco upper stories, balconies and enlarged shed dormers added (still held).

Regenerated from bespoke `pipeline/manual/91000137.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/91000137-*.pdf).

Evidence: 2.5st English Cottage brick 1st/stucco 2nd, double bellcast gable intersecting east front gable, shed dormers casements, hooded stained-glass entrance east, balconies, south brick terrace; photo east front; no plan dims in nomination
Decision: Match: Old 6869fe23 contains 1965 SW Montgomery Pl but sprawling 400m2/25.8x27.7m irregular incl terraces/decks/garage; no delineated main-block lobe articulates (east protrusion + south terrace + west mass merge), neighbours addressed 1987/1993 rejected
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.0, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 2.0} mean 2.9. Footprint-fit >=2.5 required to publish.
Result: HELD GERS 6869fe23-6b15-4d1e-b305-364c193cc6f4 models/oregon/multnomah/models-by-gers/6869fe23-6b15-4d1e-b305-364c193cc6f4.gltf bytes=70787 sha256=a3510af1dabf3961a5059db21448965cf21afe554b85fcc1864906a337bbeeb1
Gaps: Main-block lobe not delineated in sprawling polygon
Held reason: Latest Overture 2026-12-16.0 unchanged: 6869fe23 contains 1965 SW Montgomery Pl but sprawling 400m2/25.8x27.7m merges house with south terrace/decks/garage; no plan dims in nomination and no articulated main-block lobe, footprint-fit 2/5 <2.5. Held pending footprint split/redraw.
