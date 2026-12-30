---
nrhp_ref: '82003745'
nrhp_refs_all:
- '82003745'
name: Mills, Lewis H., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2039 NW Irving St.
gers_id: 245ae266-c823-41c1-824c-39aa83e462ba
status: finished
publishable: true
held_reason: null
lon: -122.6933618
lat: 45.5279113
eave_height_m: 8.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003745
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/82003745.py
model_file: models/oregon/multnomah/models-by-gers/245ae266-c823-41c1-824c-39aa83e462ba.gltf
index: models/oregon/multnomah/index.yaml
---

# 82003745 — Mills, Lewis H., House

2039 NW Irving St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `245ae266-c823-41c1-824c-39aa83e462ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003745.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003745 — Mills, Lewis H., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Colonial Revival Mills townhouse 46x28ft + kitchen wing, 35ft high, channel siding quoins, hipped roof entablature, round-arch dormers, 2 tall brick chimneys, shutters; photo south front

Model: bespoke `pipeline/manual/82003745.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 182 m2, GERS `245ae266-c823-41c1-824c-39aa83e462ba`).
Eave 8.2 m, total 10.7 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
dormers/chimneys missing; dormers, chimneys and entablature band added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/82003745.py`; packet `models/oregon/by-gers/245ae266-c823-41c1-824c-39aa83e462ba/model.gltf` +
`metadata.json` (189031 bytes, sha256 37e365d0c53d…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/82003745-Text.pdf`), nomination photos viewed (`82003745-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: oversize arch panel removed, flat-canopy portico added, dormers enlarged, second end chimney, entablature band kept. Regenerated bespoke script (no procedural generator), render3 saved: render3.
