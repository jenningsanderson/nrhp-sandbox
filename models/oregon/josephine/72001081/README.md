---
nrhp_ref: '72001081'
nrhp_refs_all:
- '72001081'
name: Wolf Creek Tavern
state: oregon
county: Josephine
county_slug: josephine
city: Wolf Creek
address: West side, Old Pacific Highway, OR 99, About .5 mi N of US 5
gers_id: 423d5405-6006-4fbc-aa65-fc626ec41ff2
status: held
publishable: false
held_reason: Footprint 626m2 bbox 43x27.8m vs nomination main 20x43ft + full-length 8ft double veranda
  + 25x40ft ell (~205m2 before 1925 dormitory wing); oversize/merges later wing and secondary mass, needs
  rematch/splitting (independent review demotion)
lon: -123.3961686
lat: 42.6951129
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001081
quality:
  verdict: held
  held_reason: Footprint 626m2 bbox 43x27.8m vs nomination main 20x43ft + full-length 8ft double veranda
    + 25x40ft ell (~205m2 before 1925 dormitory wing); oversize/merges later wing and secondary mass,
    needs rematch/splitting (independent review demotion)
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/72001081.py
model_file: models/oregon/josephine/models-by-gers/423d5405-6006-4fbc-aa65-fc626ec41ff2.gltf
index: models/oregon/josephine/index.yaml
---

# 72001081 — Wolf Creek Tavern

West side, Old Pacific Highway, OR 99, About .5 mi N of US 5, Wolf Creek, Josephine County, Oregon.

Status **held** — held: Footprint 626m2 bbox 43x27.8m vs nomination main 20x43ft + full-length 8ft double veranda + 25x40ft ell (~205m2 before 1925 dormitory wing); oversize/merges later wing and secondary mass, needs rematch/splitting (independent review demotion). GERS `423d5405-6006-4fbc-aa65-fc626ec41ff2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72001081.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**72001081 — Wolf Creek Tavern (Wolf Creek)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/72001081-Text.pdf, 72001081-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st tavern main end-gable 20x43ft full-length double veranda 8ft under gable slope, ell + 1925 guest wing, shiplap, chimneys; photo white 2st inn veranda

Model: bespoke `pipeline/manual/72001081.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 626 m2, GERS `423d5405-6006-4fbc-aa65-fc626ec41ff2`).
Eave 6.0 m, total 8.8 m, roof `gable`, floors/opening rows 2,
front azimuth ~74deg. Features written in script: porch2, chimneys:2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/72001081.py`; packet `models/oregon/by-gers/423d5405-6006-4fbc-aa65-fc626ec41ff2/model.gltf` +
`metadata.json` (183225 bytes, sha256 1018611eadd4…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/72001081-Text.pdf`), nomination photos viewed (`72001081-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: DEMOTED publishable->held: footprint 626m2 vs Sec7 main 20x43ft + 8ft double veranda + 25x40ft ell (~205m2 before dormitory wing); merges later wing/secondary mass, needs rematch/splitting. Full-length double veranda posts/rails under gable slope added per Sec7/photo; held flag set. Regenerated bespoke script (no procedural generator), render3 saved: render3.
