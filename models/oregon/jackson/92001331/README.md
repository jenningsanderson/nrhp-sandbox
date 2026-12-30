---
nrhp_ref: '92001331'
nrhp_refs_all:
- '92001331'
name: Wagner Creek School
state: oregon
county: Jackson
county_slug: jackson
city: Talent
address: 8448 Wagner Creek Rd.
gers_id: d7349ea0-f2f3-4e85-a6b7-2b26119210fb
status: finished
publishable: true
held_reason: null
lon: -122.79189613809524
lat: 42.212265847619044
eave_height_m: 4.8
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001331
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **HELD — oversize/merged footprint vs documented main volume
    | Verdict: **HELD preserved — oversize/merged footprint vs documented 90x26ft main volume independentReviewNote:
    same-agent critical judge second/third pass (depth 2/2); NOT independent review independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001331.py
model_file: models/oregon/jackson/models-by-gers/d7349ea0-f2f3-4e85-a6b7-2b26119210fb.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.79189613809524
  lat: 42.212265847619044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000150000000db55cecacb25ec07854466d2c1b4540dd616e52acb25ec0f95404ee2f1b4540b9c7d287aeb25ec0589fbcd9301b4540836c59beaeb25ec01de967452f1b4540bf709d35aeb25ec0dccbc7ff2e1b4540424fb978aeb25ec024f48eae2d1b45405f341aafafb25ec03cc093162e1b4540e1293f04b0b25ec078f821252c1b454000ea61c3aeb25ec0796eebb82b1b4540129a6e23afb25ec086c6b887291b454023788da7afb25ec068ad0dba291b45406b6c0abfafb25ec00ff27a30291b4540170fef39b0b25ec0621ee857291b45402fc4ea8fb0b25ec0ce082582271b454053758f6caeb25ec06fec7eba261b4540e2d3522faeb25ec0c2887d02281b4540488556ccadb25ec098dbbddc271b45402a6f4738adb25ec0026c9b3d2b1b45407ee36bcfacb25ec0ae3f2e162b1b454048febb99acb25ec0f5a33c4e2c1b45400db55cecacb25ec07854466d2c1b4540
  bbox:
  - -122.7920265
  - 42.2121194
  - -122.7917677
  - 42.2124283
  index_anchor_offset_m: 1.02
---

# 92001331 — Wagner Creek School

8448 Wagner Creek Rd., Talent, Jackson County, Oregon.

Status **finished**. GERS `d7349ea0-f2f3-4e85-a6b7-2b26119210fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001331.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Porches/NE addition in polygon, main volume oversize

## Judge / review summary

Review verdicts: Verdict: **HELD — oversize/merged footprint vs documented main volume | Verdict: **HELD preserved — oversize/merged footprint vs documented 90x26ft main volume independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001331 — Wagner Creek School — REVIEW**

Verdict: **HELD — oversize/merged footprint vs documented main volume**
Script: `pipeline/manual/92001331.py` · Renders: render1, render2 (viewed)
Sources: Search-indexed description snippets + SOHS + Wikimedia photo viewed (substitute). Nomination PDFs were NOT in `conflation/oregon/cache/` and NPS was not fetched per instruction; substitute sources are labelled in metadata materials. No claim of nomination photo review.

### Evidence used
1929 Colonial Revival; 1 story + daylight basement; ~90x26ft stucco concrete; hipped tile roof; gable porches; arched portal/keystone; window bands; six-sided louvered belfry + steep spire/ball

### Iterations (render vs substitute photo)
Render1: hip roof too flat, window bands oversized. Fix: ridge 8.1->8.9m, belfry raised with roof, narrower windows. Render2: portico/belfry/window banks/basement read vs photo; sprawling plan is the footprint itself.

### Gaps / held reason
Nomination cache ABSENT, NPS not fetched — nomination NOT read/photo-reviewed (snippets only). Footprint 367m2/bbox 21x34m vs main 217m2; porches+NE addition merged. Front orientation inferred east.

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **HELD preserved — oversize/merged footprint vs documented 90x26ft main volume**
Sources now in cache: Nomination Text Sec.7 read; Photos pp.1-20 viewed (photos 1-10). This supersedes the sculptor's cache-absent/substitute-only claim above.
Render2 viewed vs nomination; largest discrepancies fixed, script rerun as iteration 3, render3 viewed:
- Roof corrected brown tile -> dark concrete shingle; stucco warmed
- Window bands rebuilt: 5 sash + transom row per E classroom, basement row; S main windows removed, N casements only
- Portico narrowed/tallened to temple front with recessed arched portal, keystone, paired pilasters, wide steps; window wall removed
- Belfry narrowed, louvered (light) instead of dark glass, taller steep lead roof + ball + long finial to 14.3m
Remaining gaps: Rear porch enclosure/NE addition simplified within footprint roof; sprawling plan is the merged footprint itself.
