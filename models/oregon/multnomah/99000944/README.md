---
nrhp_ref: '99000944'
nrhp_refs_all:
- '99000944'
name: Crum, Virgil and Beulah, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4438 NE Alameda St.
gers_id: 7bc0ac11-460d-4eea-971d-1ef1283d2774
status: finished
publishable: true
held_reason: null
lon: -122.61799489333333
lat: 45.54304627333333
eave_height_m: 7.4
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000944.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000944.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000944
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/99000944.py
model_file: models/oregon/multnomah/models-by-gers/7bc0ac11-460d-4eea-971d-1ef1283d2774.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.61799489333333
  lat: 45.54304627333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000e84aa9f08ca75ec021f5e85784c54640f351eba28da75ec01513e51c86c54640162532bd8ea75ec0aabe4e4585c54640c3407c058ea75ec0b7a0528083c54640fe80070690a75ec0b8a68af381c546408d6f39a88ea75ec0dda282797ec5464023bf7e888da75ec018737c597fc546408ee89e758da75ec08f8f71207fc54640302e55698ba75ec05f059db580c546409521d8028ca75ec05eff644282c54640be7273e08ba75ec06432665c82c54640fa731b1e8ca75ec099a14cfe82c54640bee5a03a8ca75ec0282e22e582c5464023d923d48ca75ec057ac866984c54640e84aa9f08ca75ec021f5e85784c54640
  bbox:
  - -122.6181655
  - 45.5429222
  - -122.617884
  - 45.5431553
  index_anchor_offset_m: 2.62
---

# 99000944 — Crum, Virgil and Beulah, House

4438 NE Alameda St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7bc0ac11-460d-4eea-971d-1ef1283d2774`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000944.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000944 — Crum, Virgil and Beulah, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Gothic Revival granite stone/clapboard, steep hip, pointed-arch windows, bargeboard/finial entrance gable, copper canopy, stone chimney, attached garage in footprint; photo front

Model: bespoke `pipeline/manual/99000944.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 285 m2, GERS `7bc0ac11-460d-4eea-971d-1ef1283d2774`).
Eave 7.4 m, total 11.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: steep Gothic hip read shallow, dormer buried; ridge raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/99000944.py`; packet `models/oregon/by-gers/7bc0ac11-460d-4eea-971d-1ef1283d2774/model.gltf` +
`metadata.json` (250085 bytes, sha256 ccc6c2820263…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: central stone entrance gable with finial, copper canopy and dominant stone chimney missing; entrance gablet/arch, canopy porch, enlarged dormer and stone chimney added.

Regenerated from bespoke `pipeline/manual/99000944.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
