---
nrhp_ref: '89000047'
nrhp_refs_all:
- '89000047'
name: St. Elizabeth Hospital (Old)
state: oregon
county: Baker
county_slug: baker
city: Baker
address: 2365 Fourth St.
gers_id: c9ca606f-51ef-49f2-89dd-efe4771d1193
status: finished
publishable: true
held_reason: null
lon: -117.8347637
lat: 44.7803021
eave_height_m: 12.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000047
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
source_script: pipeline/manual/89000047.py
model_file: models/oregon/baker/models-by-gers/c9ca606f-51ef-49f2-89dd-efe4771d1193.gltf
index: models/oregon/baker/index.yaml
---

# 89000047 — St. Elizabeth Hospital (Old)

2365 Fourth St., Baker, Baker County, Oregon.

Status **finished**. GERS `c9ca606f-51ef-49f2-89dd-efe4771d1193`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000047.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000047 — St. Elizabeth Hospital (Old) (Baker)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/89000047-Text.pdf, 89000047-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 3st+high basement Jacobethan quarry-faced tuff H-plan 163x140ft, parapet gables entrance pavilion cross, polygonal bay, Tuscan portico, paired windows; photo stone hospital gable pavilion

Model: bespoke `pipeline/manual/89000047.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 1371 m2, GERS `c9ca606f-51ef-49f2-89dd-efe4771d1193`).
Eave 12.5 m, total 15.5 m, roof `flat`, floors/opening rows 4,
front azimuth ~91deg. Features written in script: gablets:2, bay, columns:4, bands.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89000047.py`; packet `models/oregon/by-gers/c9ca606f-51ef-49f2-89dd-efe4771d1193/model.gltf` +
`metadata.json` (1204787 bytes, sha256 912c176eed0a…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000047-Text.pdf`), nomination photos viewed (`89000047-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: central entrance pavilion with parapet gable/cross and Tuscan portico were offset/absent; central parapet-gabled pavilion, cross and portico columns added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
