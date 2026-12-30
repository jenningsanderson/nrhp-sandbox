---
nrhp_ref: '99000946'
nrhp_refs_all:
- '99000946'
name: Nauke, William and Nannie, House
state: oregon
county: Josephine
county_slug: josephine
city: Kerby
address: 24195 Redwood Highway
gers_id: 96e643c0-1e87-40f5-9bb8-49a9d4b2efe1
status: held
publishable: false
held_reason: Footprint 687m2 bbox 31x36m merges house+annex+museum buildings, not single house; needs
  footprint splitting/rematch
lon: -123.650294
lat: 42.1970871
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000946.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000946.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000946
quality:
  verdict: held
  held_reason: Footprint 687m2 bbox 31x36m merges house+annex+museum buildings, not single house; needs
    footprint splitting/rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merges-complex
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 687m2 bbox 31x36m merges house+annex+museum
    buildings, not single house; needs footprint splitting/rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/99000946.py
model_file: models/oregon/josephine/models-by-gers/96e643c0-1e87-40f5-9bb8-49a9d4b2efe1.gltf
index: models/oregon/josephine/index.yaml
---

# 99000946 — Nauke, William and Nannie, House

24195 Redwood Highway, Kerby, Josephine County, Oregon.

Status **held** — held: Footprint 687m2 bbox 31x36m merges house+annex+museum buildings, not single house; needs footprint splitting/rematch. GERS `96e643c0-1e87-40f5-9bb8-49a9d4b2efe1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000946.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merges-complex

## Gaps

- Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W
- HELD: Footprint 687m2 bbox 31x36m merges house+annex+museum buildings, not single house; needs footprint splitting/rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 687m2 bbox 31x36m merges house+annex+museum buildings, not single house; needs footprint splitting/rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000946 — Nauke, William and Nannie, House (Kerby)**

Verdict: HELD — Footprint 687m2 bbox 31x36m merges house+annex+museum buildings, not single house; needs footprint splitting/rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/99000946-Text.pdf, 99000946-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st vernacular I-house T-plan, drop siding, west front full-width 2st screened porch, rear gable ell; photo historic house behind picket fence

Model: bespoke `pipeline/manual/99000946.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 687 m2, GERS `96e643c0-1e87-40f5-9bb8-49a9d4b2efe1`).
Eave 6.2 m, total 8.8 m, roof `gable`, floors/opening rows 2,
front azimuth ~264deg. Features written in script: porch2, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W. HELD: Footprint 687m2 bbox 31x36m merges house+annex+museum buildings, not single house; needs footprint splitting/rematch
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/99000946.py`; packet `models/oregon/by-gers/96e643c0-1e87-40f5-9bb8-49a9d4b2efe1/model.gltf` +
`metadata.json` (156312 bytes, sha256 310169996851…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000946-Text.pdf`), nomination photos viewed (`99000946-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (687m2 footprint merges house+annex+museum); two-story screened west porch screens/posts per Sec7 added; held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
