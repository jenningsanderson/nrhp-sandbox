---
nrhp_ref: '75001584'
nrhp_refs_all:
- '75001584'
name: Whisky Creek Cabin
state: oregon
county: Josephine
county_slug: josephine
city: Wolf Creek
address: 10 mi. W of Wolf Creek at Rogue River
gers_id: ee279eb2-de34-4a68-94b3-e4dd53909eb1
status: held
publishable: false
held_reason: Footprint 141m2 vs cabin+porches ~96m2 (17.5+16 x 31ft); oversize/merges outbuilding mass,
  needs rematch
lon: -123.6346291
lat: 42.6605357
eave_height_m: 2.7
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001584
quality:
  verdict: held
  held_reason: Footprint 141m2 vs cabin+porches ~96m2 (17.5+16 x 31ft); oversize/merges outbuilding mass,
    needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 141m2 vs cabin+porches ~96m2 (17.5+16 x 31ft);
    oversize/merges outbuilding mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/75001584.py
model_file: models/oregon/josephine/models-by-gers/ee279eb2-de34-4a68-94b3-e4dd53909eb1.gltf
index: models/oregon/josephine/index.yaml
---

# 75001584 — Whisky Creek Cabin

10 mi. W of Wolf Creek at Rogue River, Wolf Creek, Josephine County, Oregon.

Status **held** — held: Footprint 141m2 vs cabin+porches ~96m2 (17.5+16 x 31ft); oversize/merges outbuilding mass, needs rematch. GERS `ee279eb2-de34-4a68-94b3-e4dd53909eb1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001584.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W
- HELD: Footprint 141m2 vs cabin+porches ~96m2 (17.5+16 x 31ft); oversize/merges outbuilding mass, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 141m2 vs cabin+porches ~96m2 (17.5+16 x 31ft); oversize/merges outbuilding mass, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**75001584 — Whisky Creek Cabin (Wolf Creek)**

Verdict: HELD — Footprint 141m2 vs cabin+porches ~96m2 (17.5+16 x 31ft); oversize/merges outbuilding mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/75001584-Text.pdf, 75001584-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: main cabin 17.5x31ft, full-length 8ft porches both sides, untreated vertical logs, roll-roof gable, stone fireplace; photo low log cabin with porch

Model: bespoke `pipeline/manual/75001584.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 141 m2, GERS `ee279eb2-de34-4a68-94b3-e4dd53909eb1`).
Eave 2.7 m, total 4.4 m, roof `gable`, floors/opening rows 1,
front azimuth ~73deg. Features written in script: porch_wide, chimneys:1, logbands.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W. HELD: Footprint 141m2 vs cabin+porches ~96m2 (17.5+16 x 31ft); oversize/merges outbuilding mass, needs rematch
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/75001584.py`; packet `models/oregon/by-gers/ee279eb2-de34-4a68-94b3-e4dd53909eb1/model.gltf` +
`metadata.json` (65548 bytes, sha256 b6ede31802e8…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/75001584-Text.pdf`), nomination photos viewed (`75001584-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (oversize footprint merges fruit-room/outbuilding); full-length porches on BOTH long sides per Sec7/photo (render2 had one floating porch slab) and stone fireplace chimney added; held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
