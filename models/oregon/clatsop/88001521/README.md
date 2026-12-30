---
nrhp_ref: '88001521'
nrhp_refs_all:
- '88001521'
name: Warren, Daniel Knight, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Warrenton
address: 107 Skipanon Rd.
gers_id: 1c89096c-8fea-436a-bad3-f241da07d689
status: finished
publishable: true
held_reason: null
lon: -123.9219286
lat: 46.1684544
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001521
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
source_script: pipeline/manual/88001521.py
model_file: models/oregon/clatsop/models-by-gers/1c89096c-8fea-436a-bad3-f241da07d689.gltf
index: models/oregon/clatsop/index.yaml
---

# 88001521 — Warren, Daniel Knight, House

107 Skipanon Rd., Warrenton, Clatsop County, Oregon.

Status **finished**. GERS `1c89096c-8fea-436a-bad3-f241da07d689`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001521.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001521 — Warren, Daniel Knight, House (Warrenton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/88001521-Text.pdf, 88001521-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2.5st Queen Anne/Eastlake shiplap 24x60ft, east front narrow gable vergeboard, wrap veranda, polygonal side bays, tall corbelled chimneys, segmental windows; photo tall gabled house veranda bay

Model: bespoke `pipeline/manual/88001521.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 199 m2, GERS `1c89096c-8fea-436a-bad3-f241da07d689`).
Eave 7.4 m, total 10.6 m, roof `gable`, floors/opening rows 3,
front azimuth ~91deg. Features written in script: porch, bay, gablets:1, chimneys:2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/88001521.py`; packet `models/oregon/by-gers/1c89096c-8fea-436a-bad3-f241da07d689/model.gltf` +
`metadata.json` (264629 bytes, sha256 f58e6f87b280…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/88001521-Text.pdf`), nomination photos viewed (`88001521-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: narrow east front gable/vergeboard and wrap veranda read as side block; enlarged front gablet, veranda posts and polygonal bay mullions added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
