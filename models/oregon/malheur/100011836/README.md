---
nrhp_ref: '100011836'
nrhp_refs_all:
- '100011836'
name: Owyhee Grocery
state: oregon
county: Malheur
county_slug: malheur
city: Nyssa
address: 2499 OR-201
gers_id: 4e95758b-1eb9-4689-a7a9-e0c95c65f97f
status: finished
publishable: true
held_reason: null
lon: -117.0558957
lat: 43.7947509
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011836.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011836.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011836
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100011836.py
model_file: models/oregon/malheur/models-by-gers/4e95758b-1eb9-4689-a7a9-e0c95c65f97f.gltf
index: models/oregon/malheur/index.yaml
---

# 100011836 — Owyhee Grocery

2499 OR-201, Nyssa, Malheur County, Oregon.

Status **finished**. GERS `4e95758b-1eb9-4689-a7a9-e0c95c65f97f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011836.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- SUBSTITUTE: NPS Text/Photos PDFs not digitized (PNG placeholders in cache); Oregon SHPO nomination SG100011836 used, cached as 100011836-Substitute-SHPO.pdf

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100011836 — Owyhee Grocery (Nyssa)**

Verdict: Publishable (pending separate reviewer)

Source: Oregon SHPO substitute nomination SG100011836 (NPS Text/Photos not digitized; PNG placeholders cached), cache conflation/oregon/cache/100011836-Substitute-SHPO.pdf.
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: SUBSTITUTE Oregon SHPO nomination SG100011836 (NPS PDFs not digitized, PNG placeholders): 1933 Owyhee Grocery 1-story irregular ~3600sqft, gable roof, NE parapeted gable petrified wood+volcanic rock facade central arched doorway flanked window+door each side, NW/SE additions log/dark siding; SHPO photos NE facade

Model: bespoke `pipeline/manual/100011836.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 397 m2, GERS `4e95758b-1eb9-4689-a7a9-e0c95c65f97f`).
Eave 3.8 m, total 6.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
parapeted gable/arch entry underscaled; enlarged gablet and arch front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/100011836.py`; packet `models/oregon/by-gers/4e95758b-1eb9-4689-a7a9-e0c95c65f97f/model.gltf` +
`metadata.json` (96408 bytes, sha256 933001b33c68…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (SUBSTITUTE Oregon SHPO nomination SG100011836, cache conflation/oregon/cache/100011836-Substitute-SHPO.pdf; NPS Text/Photos caches are placeholders), substitute nomination photos viewed, render2 compared, render3 saved.
- Largest discrepancy fixed: substitute SHPO source labelled; azimuth to NE parapeted-gable facade, peak raised to documented 25ft, petrified-wood facade darkened to amber/brown stone, arched doorway scaled.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
