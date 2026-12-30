---
nrhp_ref: '93000927'
nrhp_refs_all:
- '93000927'
name: Broadway Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 10 NW. Broadway
gers_id: 267d70c7-8917-4ac1-8caa-44e1219804ae
status: finished
publishable: true
held_reason: null
lon: -122.6770572857143
lat: 45.52332682857143
eave_height_m: 13.5
total_height_m: 14.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000927.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000927.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000927
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 27.7x30.3m matches 90x100ft; solid footprint vs U-plan lightwell flagged
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000927.py
model_file: models/oregon/multnomah/models-by-gers/267d70c7-8917-4ac1-8caa-44e1219804ae.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6770572857143
  lat: 45.52332682857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f97da42d53ab5ec08da5fe30f8c24640c4f4184053ab5ec0bae9e0aafcc246401d0f6c4b53ab5ec01e8f7461ffc2464058cbf85253ab5ec04d69fd2d01c346405b45da2159ab5ec0be8003ff00c34640c757f1fc58ab5ec0febc0402f8c24640f97da42d53ab5ec08da5fe30f8c24640
  bbox:
  - -122.6773152
  - 45.5231936
  - -122.6769518
  - 45.5234735
  index_anchor_offset_m: 8.74
---

# 93000927 — Broadway Hotel

10 NW. Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `267d70c7-8917-4ac1-8caa-44e1219804ae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000927.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 27.7x30.3m matches 90x100ft; solid footprint vs U-plan lightwell flagged

## Gaps

- Render1 fix: AZ to west/south fronts, flat-roof fan replaced with slab (read as open courtyard); U lightwell interior not modeled (footprint solid); capital swags/medallions/dentils simplified to bands/pilasters
- Roof sign in historic photos not modeled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000927 Broadway Hotel (Portland) — manual review**

GERS: 267d70c7-8917-4ac1-8caa-44e1219804ae

### Evidence (nomination text read + photos viewed)
- Text: 4-story U brick 90x100ft, 5-bay south/west facades tripartite center/paired ends, buff brick pilasters, sheet-metal frieze/cornice, brick parapet, stringcourse, storefronts, west marquee
- Photos viewed: corner hotel block, pilaster bays, heavy cornice/parapet, awnings, fire escapes, roof sign (not modeled)

### Gaps / simplifications
- Render1 fix: AZ to west/south fronts, flat-roof fan replaced with slab (read as open courtyard); U lightwell interior not modeled (footprint solid); capital swags/medallions/dentils simplified to bands/pilasters
- Roof sign in historic photos not modeled

### Footprint
Footprint 27.7x30.3m matches 90x100ft; solid footprint vs U-plan lightwell flagged

### Iteration
Render1 viewed against photos, largest discrepancies fixed, render2 viewed. Renders: render1, render2. Eave 13.5 m, total 14.05 m, 1984 triangles, 291915 bytes. Held: False.

### Independent review (render3, reviewer did not sculpt) — FIXED publishable
Cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed. Roof slab was offset (b.cx centroid) leaving triangular open-courtyard read; recentered to footprint bbox and raised, upper windows 5 single ->10 paired/tripartite-density per facade, cornice band deepened, south awning deepened. Footprint 844m2 vs 90x100ft=836m2 excellent; solid vs U-lightwell interior flagged — stands. Roof triangle in PNG is painter-sort artifact, slab present in glTF. Iterations: 3. Output: 291915 bytes, 1984 tris, eave 13.5m total 14.05m. Held: False.
