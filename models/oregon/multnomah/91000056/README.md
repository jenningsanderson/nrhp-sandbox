---
nrhp_ref: '91000056'
nrhp_refs_all:
- '91000056'
name: Elm Street Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1825--1837 SW Elm St.
gers_id: 510559f7-f019-4af1-b1b1-aafcf27f8fbf
status: finished
publishable: true
held_reason: null
lon: -122.6973938
lat: 45.5098562
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000056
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
source_script: pipeline/manual/91000056.py
model_file: models/oregon/multnomah/models-by-gers/510559f7-f019-4af1-b1b1-aafcf27f8fbf.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000056 — Elm Street Apartments

1825--1837 SW Elm St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `510559f7-f019-4af1-b1b1-aafcf27f8fbf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000056.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000056 — Elm Street Apartments (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1916 Craftsman Elm St Apartments 8-unit 2st U-plan central courtyard, four 2st porches flanking courtyard, low-pitch hip roof, brick/stucco/half-timber bands, daylight basement, brick chimneys; photo courtyard porches gabled/hipped roofs

Model: bespoke `pipeline/manual/91000056.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 656 m2, GERS `510559f7-f019-4af1-b1b1-aafcf27f8fbf`).
Eave 6.8 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
brick chimney over hip roof; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91000056.py`; packet `models/oregon/by-gers/510559f7-f019-4af1-b1b1-aafcf27f8fbf/model.gltf` +
`metadata.json` (261293 bytes, sha256 bfe539949a61…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/91000056-Text.pdf), nomination photos viewed (conflation/oregon/cache/91000056-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: gabled porch roofs added over two-storey porches, chimney raised above hip roof. Regenerated bespoke script (no procedural generator), render3 saved: render3.
