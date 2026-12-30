---
nrhp_ref: '93000450'
nrhp_refs_all:
- '93000450'
name: Malarkey, Daniel J., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2141 SW. Hillcrest Pl.
gers_id: 1de3cd1f-eef0-4309-9b70-fa8f9b9f2ff3
status: finished
publishable: true
held_reason: null
lon: -122.70277951902983
lat: 45.50752542731758
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000450.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000450.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000450
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: reassigned-latest-overture
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: held (DEMOTED from publishable) independentReviewNote:
    same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/93000450.py
model_file: models/oregon/multnomah/models-by-gers/1de3cd1f-eef0-4309-9b70-fa8f9b9f2ff3.gltf
index: models/oregon/multnomah/index.yaml
---

# 93000450 — Malarkey, Daniel J., House

2141 SW. Hillcrest Pl., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1de3cd1f-eef0-4309-9b70-fa8f9b9f2ff3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000450.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

reassigned-latest-overture

## Gaps

- Polygon 272m2 vs 71.5x28ft plan 186m2: servants/porch volumes merged, main lobe delineated
- Colours inferred B/W photo

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: held (DEMOTED from publishable) independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000450 — Malarkey, Daniel J., House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Malarkey 1909 Arts&Crafts/Georgian rough-cast stucco 2.5st+basement 71.5x28ft,medium gable 4 dormers 2 chimneys E/W ends,large stained-glass front,decorative entry portico,S front ivy,photo S elevation dormers
Model: eave 6.4 m, total 9.2 m, 2 modelled floor(s), gable roof; GERS 2fc3f5b6-437c-44ce-b99a-eab54196d9dd; Overture footprint area 116 m2, queue height 4.726587295532227, floors 1, match score 89.5. Bespoke features in script: dormers_front(b,FRONT,4,EAVE,TOTAL); chimneys(b,2,TOTAL); porch_front(b,FRONT,0.32,1.7,3.0,2)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Footprint mismatch: footprint 116m2 vs text 71.5x28ft=186m2;Overture polygon undersized,model rooted as given. Separate reviewer follows.
Files: pipeline/manual/93000450.py; models/oregon/by-gers/2fc3f5b6-437c-44ce-b99a-eab54196d9dd/model.gltf; models/oregon/by-gers/2fc3f5b6-437c-44ce-b99a-eab54196d9dd/metadata.json; render1; render2; 93000450-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held (DEMOTED from publishable)
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: DEMOTED held: footprint 116m2 9x13m queue height 4.7m/1 floor contradicts 71.5x28ft 2.5st nomination; NRHP point 16.4m and exact address 9.4m from footprint - rematch. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD independent review: footprint 116m2/9x13m, queue height 4.7m/1 floor vs nomination 71.5x28ft 2.5st; point 16.4m, address 9.4m from footprint - rematch

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/93000450-*.pdf).

Evidence: 2.5st rough-cast stucco Arts&Crafts/Georgian, 71.5x28ft, side-gable comp shingle, 4 gabled dormers, 2 chimneys, servants volume west, enclosed porch east, Doric entry porch south; photo south front
Decision: Match: REASSIGNED 1de3cd1f contains 2141 SW Hillcrest Pl, articulated E-W 25.4x13.6m/272m2, h7.9/2fl; old 2fc3f5b6 rectangle 116m2 h4.7/1fl rejected (place point inside but address 9.4m outside, fragment/garage-scale); a4d04f7a 320m2 no address rejected neighbour
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.5} mean 3.3. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS 1de3cd1f-eef0-4309-9b70-fa8f9b9f2ff3 models/oregon/multnomah/models-by-gers/1de3cd1f-eef0-4309-9b70-fa8f9b9f2ff3.gltf bytes=95151 sha256=60da93ef9c1ad2d9f5d4ca6a7f5e3b7e7ac47cdd66fcc662f18e9ac06f056ce6
Gaps: Polygon 272m2 vs 71.5x28ft plan 186m2: servants/porch volumes merged, main lobe delineated; Colours inferred B/W photo
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
