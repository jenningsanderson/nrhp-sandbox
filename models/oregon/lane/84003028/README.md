---
nrhp_ref: '84003028'
nrhp_refs_all:
- '84003028'
name: Shelton--McMurphey House and Grounds
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 303 Willamette St.
gers_id: ec4f79ac-64b7-4f9d-a68a-0e802ca9179d
status: finished
publishable: true
held_reason: null
lon: -123.0921616
lat: 44.0564166
eave_height_m: 7.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003028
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
source_script: pipeline/manual/84003028.py
model_file: models/oregon/lane/models-by-gers/ec4f79ac-64b7-4f9d-a68a-0e802ca9179d.gltf
index: models/oregon/lane/index.yaml
---

# 84003028 — Shelton--McMurphey House and Grounds

303 Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `ec4f79ac-64b7-4f9d-a68a-0e802ca9179d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003028.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003028 — Shelton--McMurphey House and Grounds (Eugene)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st+attic Queen Anne Shelton-McMurphey, irregular plan, overhanging gables dormers hips flat deck, large circular/octagonal tower spire, ornate open porch, bracketed cornices; historic SW photo

Model: bespoke `pipeline/manual/84003028.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 206 m2, GERS `ec4f79ac-64b7-4f9d-a68a-0e802ca9179d`).
Eave 7.6 m, total 12.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
tower spire missing; turret, porch and gablet added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84003028.py`; packet `models/oregon/by-gers/ec4f79ac-64b7-4f9d-a68a-0e802ca9179d/model.gltf` +
`metadata.json` (174506 bytes, sha256 465b84b1af37…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/84003028-Text.pdf`), nomination photos viewed (`84003028-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: circular tower raised/steepened spire, porch narrowed, gable reduced, azimuth to south front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
