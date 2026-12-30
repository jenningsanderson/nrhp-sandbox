---
nrhp_ref: '100003054'
nrhp_refs_all:
- '100003054'
name: Goldsmith, Bernard and Emma, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1507 NW 24th Ave.
gers_id: 175b3c63-fbd0-4408-a8f9-e5568bab9fae
status: finished
publishable: true
held_reason: null
lon: -122.7011416
lat: 45.5334675
eave_height_m: 6.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003054
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: wall colour to grey in embedded exterior photos, shingle-clad
    upper band added, porch/gablet retained, azimuth to east front'
sculpt: sculpt.py
source_script: pipeline/manual/100003054.py
model_file: models/oregon/multnomah/models-by-gers/175b3c63-fbd0-4408-a8f9-e5568bab9fae.gltf
index: models/oregon/multnomah/index.yaml
---

# 100003054 — Goldsmith, Bernard and Emma, House

1507 NW 24th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `175b3c63-fbd0-4408-a8f9-e5568bab9fae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003054.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: wall colour to grey in embedded exterior photos, shingle-clad upper band added, porch/gablet retained, azimuth to east front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100003054 — Goldsmith, Bernard and Emma, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting. Photos embedded in Text PDF; Photos PDF placeholder/not-digitized, labelled in metadata materials.

Evidence: Shingle Style 2-story+attic, lap siding below cedar shingles above, belcast hip+cross gables, east porch wraps south on brick piers round columns, lancet window, dormer; embedded photos in Text PDF (Photos PDF placeholder)

Model: bespoke `pipeline/manual/100003054.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 194 m2, GERS `175b3c63-fbd0-4408-a8f9-e5568bab9fae`).
Eave 6.6 m, total/ridge 10.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=2.8,h0=6.0,h=10.0); chimney_at(b,b.cx-2,b.cy,10.8). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/100003054.py`; packet `models/oregon/by-gers/175b3c63-fbd0-4408-a8f9-e5568bab9fae/model.gltf` +
`metadata.json` (177644 bytes, sha256 d25183bdae59…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: wall colour to grey in embedded exterior photos, shingle-clad upper band added, porch/gablet retained, azimuth to east front.

Render3: render3. Verdict: publishable.
