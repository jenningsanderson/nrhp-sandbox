---
nrhp_ref: '96001046'
nrhp_refs_all:
- '96001046'
name: Blackburn Sanitarium
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 1842 Esplanade
gers_id: 63335a11-5296-42e0-bf64-11a8701cf52f
status: finished
publishable: true
held_reason: null
lon: -121.7735676
lat: 42.2327452
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001046.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001046.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001046
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/96001046.py
model_file: models/oregon/klamath/models-by-gers/63335a11-5296-42e0-bf64-11a8701cf52f.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.7735676
  lat: 42.2327452
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000e23fdd4081715ec040f67af7c71d4540a0504f1f81715ec0963d096cce1d454069a7e67283715ec007b13385ce1d4540ab96749483715ec082e50819c81d4540e23fdd4081715ec040f67af7c71d4540
  bbox:
  - -121.773656
  - 42.232665
  - -121.773506
  - 42.232865
  index_anchor_offset_m: 2.5
---

# 96001046 — Blackburn Sanitarium

1842 Esplanade, Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `63335a11-5296-42e0-bf64-11a8701cf52f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001046.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001046 — Blackburn Sanitarium (Klamath Falls)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st+basement Colonial Revival-Georgian brick sanitarium, hipped wood-shingle roof, concrete sills, 1918 addition 67x34ft, porte-cochere, arched entry; photo corner

Model: bespoke `pipeline/manual/96001046.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 256 m2, GERS `63335a11-5296-42e0-bf64-11a8701cf52f`).
Eave 7.4 m, total 10.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arched entry missing; arch front and belt band added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/96001046.py`; packet `models/oregon/by-gers/63335a11-5296-42e0-bf64-11a8701cf52f/model.gltf` +
`metadata.json` (111914 bytes, sha256 5792c89e3bed…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/96001046-Text.pdf`), nomination photos viewed (`96001046-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: removed full-width porch (Sec7: hipped roof without full-width porch, north arched entry + porte-cochere); arched entry reduced to stone arch surround. Regenerated bespoke script (no procedural generator), render3 saved: render3.
