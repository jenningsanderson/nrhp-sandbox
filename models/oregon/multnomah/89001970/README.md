---
nrhp_ref: '89001970'
nrhp_refs_all:
- '89001970'
name: Gedamke, William, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Gresham
address: 1304 E. Powell Blvd.
gers_id: 9477ef93-4cd7-4efb-9fa3-c39ba3b24705
status: held
publishable: false
held_reason: 'Latest Overture 2026-12-16.0: old 9477ef93 rectangle 704m2 contains Gresham Family Medicine,
  exact 1304 E Powell Blvd address point 56m SW outside polygon, no house-scale (25x40ft) lobe in +1km
  envelope; identity/siting not converged (house may be replaced), footprint-fit 1.5/5. Held pending field/OSM
  verification, do not publish as sited.'
lon: -122.4180453
lat: 45.49768
eave_height_m: 6.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001970.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001970.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001970
quality:
  verdict: held
  held_reason: 'Latest Overture 2026-12-16.0: old 9477ef93 rectangle 704m2 contains Gresham Family Medicine,
    exact 1304 E Powell Blvd address point 56m SW outside polygon, no house-scale (25x40ft) lobe in +1km
    envelope; identity/siting not converged (house may be replaced), footprint-fit 1.5/5. Held pending
    field/OSM verification, do not publish as sited.'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-merged-or-wrong: 704m2/21.5x34.8m vs house 25x40ft (~93m2)'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-merged-or-wrong: 704m2/21.5x34.8m vs house
    25x40ft (~93m2) independentReview: beveled bay narrowed, chimney total corrected, azimuth to front;
    held confirmed (704m2 vs 25x40ft house)'
sculpt: sculpt.py
source_script: pipeline/manual/89001970.py
model_file: models/oregon/multnomah/models-by-gers/9477ef93-4cd7-4efb-9fa3-c39ba3b24705.gltf
index: models/oregon/multnomah/index.yaml
---

# 89001970 — Gedamke, William, House

1304 E. Powell Blvd., Gresham, Multnomah County, Oregon.

Status **held** — held: Latest Overture 2026-12-16.0: old 9477ef93 rectangle 704m2 contains Gresham Family Medicine, exact 1304 E Powell Blvd address point 56m SW outside polygon, no house-scale (25x40ft) lobe in +1km envelope; identity/siting not converged (house may be replaced), footprint-fit 1.5/5. Held pending field/OSM verification, do not publish as sited.. GERS `9477ef93-4cd7-4efb-9fa3-c39ba3b24705`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001970.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-or-wrong: 704m2/21.5x34.8m vs house 25x40ft (~93m2)

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-merged-or-wrong: 704m2/21.5x34.8m vs house 25x40ft (~93m2)

## Judge / review summary

Review verdicts: Verdict: Held — footprint-merged-or-wrong: 704m2/21.5x34.8m vs house 25x40ft (~93m2) independentReview: beveled bay narrowed, chimney total corrected, azimuth to front; held confirmed (704m2 vs 25x40ft house)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001970 — Gedamke, William, House (Gresham)**

Verdict: Held — footprint-merged-or-wrong: 704m2/21.5x34.8m vs house 25x40ft (~93m2)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2-story Queen Anne cottage tri-gabled ell 25x40ft, patterned shingles 2nd story, beveled bays jetties brackets, front porch in ell angle, central brick chimney octagonal window; footprint 704m2 merged

Model: bespoke `pipeline/manual/89001970.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 704 m2, GERS `9477ef93-4cd7-4efb-9fa3-c39ba3b24705`).
Eave 6.4 m, total/ridge 10.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.35,w=3.2,h0=6.0,h=10.0); chimney_at(b,b.cx,b.cy,11.0). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89001970.py`; packet `models/oregon/by-gers/9477ef93-4cd7-4efb-9fa3-c39ba3b24705/model.gltf` +
`metadata.json` (182935 bytes, sha256 3544367994a3…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: beveled bay narrowed, chimney total corrected, azimuth to front; held confirmed (704m2 vs 25x40ft house).

Render3: render3. Verdict: held. Held reason: footprint-merged-or-wrong: 704m2/21.5x34.8m vs house 25x40ft (~93m2).

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/89001970-*.pdf).

Evidence: 2st Queen Anne cottage tri-gabled ell 25x40ft L-plan, patterned shingles 2nd, beveled bays jetties brackets, porch in ell angle, central brick chimney octagonal window east; photo view south front on Powell
Decision: Match: Old 9477ef93 rectangle 704m2/21.3x34.8m contains Gresham Family Medicine place, exact 1304 E Powell point 56m SW outside polygon; no house-scale lobe, neighbours commercial 1294/1312 Powell - identity/siting not converged, house may be replaced
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.0, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 1.5} mean 2.8. Footprint-fit >=2.5 required to publish.
Result: HELD GERS 9477ef93-4cd7-4efb-9fa3-c39ba3b24705 models/oregon/multnomah/models-by-gers/9477ef93-4cd7-4efb-9fa3-c39ba3b24705.gltf bytes=44499 sha256=45475275c71d8e83da395c245386ce98396af118da921b7d0c78aeb95cd3f41c
Gaps: Identity/siting not converged
Held reason: Latest Overture 2026-12-16.0: old 9477ef93 rectangle 704m2 contains Gresham Family Medicine, exact 1304 E Powell Blvd address point 56m SW outside polygon, no house-scale (25x40ft) lobe in +1km envelope; identity/siting not converged (house may be replaced), footprint-fit 1.5/5. Held pending field/OSM verification, do not publish as sited.
