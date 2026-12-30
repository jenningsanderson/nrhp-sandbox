---
nrhp_ref: '86002964'
nrhp_refs_all:
- '86002964'
name: Kane, E. C., House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 386 B St.
gers_id: 7eaaeca4-ee7a-4e0d-98bc-5ae093c60b18
status: finished
publishable: true
held_reason: null
lon: -122.7092571
lat: 42.1971262
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002964.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002964.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002964
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002964.py
model_file: models/oregon/jackson/models-by-gers/7eaaeca4-ee7a-4e0d-98bc-5ae093c60b18.gltf
index: models/oregon/jackson/index.yaml
---

# 86002964 — Kane, E. C., House

386 B St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `7eaaeca4-ee7a-4e0d-98bc-5ae093c60b18`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002964.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Cross gable simplified
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002964 — Kane, E. C., House (Ashland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/86002964-Text.pdf`, `86002964-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Italianate/Eastlake 1st wood frame L-plan rear ell, horizontal channel siding cross-gable roof boxed eaves, gable ends vertical tongue-groove knee brackets eave trusses pendants, parlor bay hip roof, front gable polygonal bracketed window bay, oriented northeast B St; photos north front bay+porch+gables channel siding

Model: bespoke `pipeline/manual/86002964.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 195 m2, GERS `7eaaeca4-ee7a-4e0d-98bc-5ae093c60b18`).
Eave 3.8 m, total 6.0 m, roof `gable_perp`, floors/opening rows 1,
front azimuth ~0deg. Features written in script: porch, bay.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Cross gable simplified. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/86002964.py`; packet `models/oregon/by-gers/7eaaeca4-ee7a-4e0d-98bc-5ae093c60b18/model.gltf` +
`metadata.json` (59967 bytes, sha256 70bafff294ca…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/86002964-Text.pdf`), nomination photos viewed (`86002964-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: cross-gable front framing polygonal bay (Sec7/photo) was a plain gable slope; front gablet and hip-roofed parlor bay added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
