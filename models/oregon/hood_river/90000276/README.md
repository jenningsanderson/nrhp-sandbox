---
nrhp_ref: '90000276'
nrhp_refs_all:
- '90000276'
name: DeHart, Edward J., House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 3820 Westcliff Dr.
gers_id: c85d2ba4-a59e-42fa-b495-81101dfdd612
status: finished
publishable: true
held_reason: null
lon: -121.5473268
lat: 45.712979000000004
eave_height_m: 6.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000276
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
source_script: pipeline/manual/90000276.py
model_file: models/oregon/hood_river/models-by-gers/c85d2ba4-a59e-42fa-b495-81101dfdd612.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.5473268
  lat: 45.712979000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d93f4f0306635ec05456d3f544db46404eee77280a635ec0e316f37343db46401f84807c09635ec08c67d0d03fdb4640aad5575705635ec02c2b4d4a41db4640d93f4f0306635ec05456d3f544db4640
  bbox:
  - -121.547495
  - 45.712885
  - -121.547201
  - 45.713042
  index_anchor_offset_m: 2.41
---

# 90000276 — DeHart, Edward J., House

3820 Westcliff Dr., Hood River, Hood River County, Oregon.

Status **finished**. GERS `c85d2ba4-a59e-42fa-b495-81101dfdd612`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000276.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000276 — DeHart, Edward J., House (Hood River)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1907-08 Lakecliff Shingle Style 2.5st T-plan 68x40ft + E extension, jerkinhead roof intersecting front/rear gables wood shingle cladding, multi-pane + leaded front window, massive basalt W chimney, enclosed sun porch + porte-cochere timber poles; photo shingled gables porch

Model: bespoke `pipeline/manual/90000276.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 260 m2, GERS `c85d2ba4-a59e-42fa-b495-81101dfdd612`).
Eave 6.6 m, total 10.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
massive basalt west chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/90000276.py`; packet `models/oregon/by-gers/c85d2ba4-a59e-42fa-b495-81101dfdd612/model.gltf` +
`metadata.json` (124688 bytes, sha256 5c761eb791f7…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/90000276-Text.pdf), nomination photos viewed (conflation/oregon/cache/90000276-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: shingle wall darkened, sun-porch glass slab broken by transom rail, massive basalt chimney enlarged, porte-cochere porch widened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
