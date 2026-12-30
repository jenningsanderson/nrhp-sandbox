---
nrhp_ref: '06001032'
nrhp_refs_all:
- '06001032'
name: Thompson--Roach Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 544-550 E. 13th Ave.
gers_id: 08099f01-a9a8-487a-9045-0d1eaff43e7b
status: finished
publishable: true
held_reason: null
lon: -123.0845036
lat: 44.0453308
eave_height_m: 4.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001032
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/06001032.py
model_file: models/oregon/lane/models-by-gers/08099f01-a9a8-487a-9045-0d1eaff43e7b.gltf
index: models/oregon/lane/index.yaml
---

# 06001032 — Thompson--Roach Building

544-550 E. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `08099f01-a9a8-487a-9045-0d1eaff43e7b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06001032.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Thompson--Roach Building (06001032) — Eugene**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 1st Mission concrete stucco/brick-veneer front 65x65ft flat parapet, N 3 bays arched parapets cartouche, center red-tile shed, arched transoms storefronts, photos N/E
- Model: 1 modelled floors, eave 4.9 m, total 5.6 m, flat roof, principal-facade azimuth 0°
- Root: Overture footprint/GERS `08099f01-a9a8-487a-9045-0d1eaff43e7b`, footprint area 444 m², queue height 4.866219997406006 m / floors None, match score 79.4 (medium), NRHP point distance 1.7 m
- Bespoke features: storefront; arch; crests(b,FRONT,EAVE,3); awning_front(b,FRONT,3.8,0.36,1.4)
- Render1 → render2: Render1 whole flat roof read red-tile; roof recoloured neutral, tile kept as centre shed/awning accent.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/06001032.py`, render1, render2, `models/oregon/by-gers/08099f01-a9a8-487a-9045-0d1eaff43e7b/model.gltf`, `models/oregon/by-gers/08099f01-a9a8-487a-9045-0d1eaff43e7b/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: arched Mission parapets at E/W bays + centre red-tile shed emphasized per Sec7/N photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
