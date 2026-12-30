---
nrhp_ref: '100007638'
nrhp_refs_all:
- '100007638'
name: State Library of Oregon
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 250 Winter St. NE
gers_id: 0ed20dfe-7cf2-4cbb-a886-f6596565819b
status: finished
publishable: true
held_reason: null
lon: -123.030959
lat: 44.9398465
eave_height_m: 16.5
total_height_m: 19.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007638
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable (substitute source labelled) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100007638.py
model_file: models/oregon/marion/models-by-gers/0ed20dfe-7cf2-4cbb-a886-f6596565819b.gltf
index: models/oregon/marion/index.yaml
---

# 100007638 — State Library of Oregon

250 Winter St. NE, Salem, Marion County, Oregon.

Status **finished**. GERS `0ed20dfe-7cf2-4cbb-a886-f6596565819b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007638.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination photos not viewed (no cache; substitute text only) - window counts per facade from text (7 east/5 south/5 north sets) approximated by edge length; seal/carving simplified; Overture heightM 11.65 contradicted by text 54ft parapet, text adopted

## Judge / review summary

Review verdicts: Verdict: **publishable (substitute source labelled) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100007638 State Library of Oregon, Salem — REVIEW**

Status: **publishable** (substitute source labelled)
Evidence: NO cache files for this ref; NPS not fetched. Substitute: Oregon SHPO nomination PDF via oregon.gov read via web. Nomination photos NOT viewed — not claimed photo-reviewed. Text: 1939 Modernist/Stripped Classical, 3 stories+basement 199.5x103ft, parapet 54ft, penthouse 85x37ft +8ft, white marble, granite base, bronze paired windows with sunburst plates, east 3 bronze doors+transoms+granite steps, seal on top band, flat roof.
Iteration: Render1 roof fan covered penthouse, seal disc floated, doors tiny. Render2 flat roof surface inside parapet, penthouse walls/top rebuilt, seal panel flush, doors/windows widened.
Gaps: Photo-unreviewed; facade window-set counts (7E/5S/5N) approximated by edge length; carving simplified; Overture height 11.65m contradicted by text 54ft parapet, text adopted.
Script: `pipeline/manual/100007638.py` · Renders: render1/render2

### Independent review (iteration 3, reviewer did not sculpt)
Verdict: **publishable (substitute source labelled)**
Findings: Cache check: only 100007638-Text.pdf.bad / -Photos.pdf.bad (2.0K PNG placeholders, not PDFs) - nomination NOT digitized in cache, sculptor did not miss usable cache. Independent review used labelled substitute Oregon SHPO nomination text (oregon.gov) read via web; nomination photos NOT viewed, not claimed photo-reviewed. Largest discrepancies vs substitute text: penthouse roof sloped wedge vs flat; bronze sunburst plate at 1st/2nd break vs between 2nd/3rd floors; window tiers continuous; entry doors/seal/steps undersized.
Render3 fixes: flat penthouse slab; 1st-floor tier separated from paired 2nd-3rd tier with sunburst plate between 2nd/3rd; taller bronze doors+transoms; wider granite steps/terrace; larger seal on top band. Render3 viewed against substitute text only. Publishable as substitute-labelled; facade window-set counts (7E/5S/5N) still approximated by edge length, carving simplified.
Script rerun as iteration 3; render3 viewed. Renders: render1/render2/render3
