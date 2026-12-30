---
nrhp_ref: '07000261'
nrhp_refs_all:
- '07000261'
name: Goldsmith, Alan and Barbara, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4140 SW Greenleaf Court
gers_id: 4a665f4b-7657-4067-b786-eae9e9eaaacc
status: finished
publishable: true
held_reason: null
lon: -122.7167008
lat: 45.502797
eave_height_m: 3.3
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000261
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
source_script: pipeline/manual/07000261.py
model_file: models/oregon/multnomah/models-by-gers/4a665f4b-7657-4067-b786-eae9e9eaaacc.gltf
index: models/oregon/multnomah/index.yaml
---

# 07000261 — Goldsmith, Alan and Barbara, House

4140 SW Greenleaf Court, Portland, Multnomah County, Oregon.

Status **finished**. GERS `4a665f4b-7657-4067-b786-eae9e9eaaacc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000261.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07000261 — Goldsmith, Alan and Barbara, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/07000261-Text.pdf, 07000261-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1st PNW Regional/Japanese, cedar T&G + stone, low pagoda hip central pavilion N-S ridges, flanking lower hip forms, glass, stone chimneys; photo house hidden in landscape, form from text

Model: bespoke `pipeline/manual/07000261.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 529 m2, GERS `4a665f4b-7657-4067-b786-eae9e9eaaacc`).
Eave 3.3 m, total 5.4 m, roof `hip`, floors/opening rows 1,
front azimuth ~270deg. Features written in script: bands, chimneys:2, glassfront.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/07000261.py`; packet `models/oregon/by-gers/4a665f4b-7657-4067-b786-eae9e9eaaacc/model.gltf` +
`metadata.json` (91824 bytes, sha256 fb491ef05b43…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/07000261-Text.pdf`), nomination photos viewed (`07000261-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: central pagoda pavilion was missing (render2 one long low hip); raised stepped pagoda central pavilion with flared eaves, entry telescope and stone chimneys emphasized per Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
