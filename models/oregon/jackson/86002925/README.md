---
nrhp_ref: '86002925'
nrhp_refs_all:
- '86002925'
name: Glenview Orchard Ensemble
state: oregon
county: Jackson
county_slug: jackson
city: Phoenix
address: 1395 Carpenter Hill Rd.
gers_id: 3961d386-1b16-44cd-9e0b-8b5bf81e8051
status: finished
publishable: true
held_reason: null
lon: -122.87101024545454
lat: 42.27914385454545
eave_height_m: 5.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002925.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002925.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002925
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002925.py
model_file: models/oregon/jackson/models-by-gers/3961d386-1b16-44cd-9e0b-8b5bf81e8051.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87101024545454
  lat: 42.27914385454545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000034e087debdb75ec07cddd8a2bb23454046065ed2bdb75ec07690323dbc234540b6735078bfb75ec0a06b0487bc2345406eade584bfb75ec0947bcbe6bb23454079f6a633c1b75ec052167431bc23454056d80c70c1b75ec0d7d2ed36b923454057cd7344beb75ec0965929a9b823454045798b2cbeb75ec04e0350d6b9234540763172bbbcb75ec08963b895b9234540e1438996bcb75ec0f3f9cd69bb23454034e087debdb75ec07cddd8a2bb234540
  bbox:
  - -122.8711815
  - 42.2790729
  - -122.8708855
  - 42.2791909
  index_anchor_offset_m: 2.17
---

# 86002925 — Glenview Orchard Ensemble

1395 Carpenter Hill Rd., Phoenix, Jackson County, Oregon.

Status **finished**. GERS `3961d386-1b16-44cd-9e0b-8b5bf81e8051`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002925.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002925 — Glenview Orchard Ensemble (Phoenix)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Glenview Orchard principal English Arts-Crafts residence (ensemble with foreman house/barn/reservoir sheds), landscaped terraces, steep gables multi-pane windows stone/granite features; aerial photo white gabled residence in orchard grounds

Model: bespoke `pipeline/manual/86002925.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 227 m2, GERS `3961d386-1b16-44cd-9e0b-8b5bf81e8051`).
Eave 5.6 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
masonry chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/86002925.py`; packet `models/oregon/by-gers/3961d386-1b16-44cd-9e0b-8b5bf81e8051/model.gltf` +
`metadata.json` (127310 bytes, sha256 0af82a63df9b…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/86002925-Text.pdf), nomination photos viewed (conflation/oregon/cache/86002925-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: wall whitened to aerial/photo, porch narrowed, gable enlarged, dormer added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
