---
nrhp_ref: 06000938
nrhp_refs_all:
- 06000938
name: Bisbee Hotel
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 229 S. 6th St.
gers_id: 78a991e2-ee3b-4926-a783-22f764b2f117
status: held
publishable: false
held_reason: 'HELD for rematch; manual model in packet, do not publish as sited. Fenestration was on wrong
  facades (sculptor SW=e0/e2; actually SW front=e4 28.2m, SE=e5): moved 6 tripartite upper + storefronts/hotel
  door to e4, SE banks to e5, roof slab realigned. FOOTPRINT WRONG: 790m2 irregular hexagon vs text 90x68ft=568m2
  (+39%), stepped NE/NW edges suggest merged adjacent mass (boundary excludes NW 1-story building). Held
  for rematch/re-digitize; do not publish as sited.'
lon: -121.7809687
lat: 42.2241157
eave_height_m: 8.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000938.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000938.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000938
quality:
  verdict: held
  held_reason: 'HELD for rematch; manual model in packet, do not publish as sited. Fenestration was on
    wrong facades (sculptor SW=e0/e2; actually SW front=e4 28.2m, SE=e5): moved 6 tripartite upper + storefronts/hotel
    door to e4, SE banks to e5, roof slab realigned. FOOTPRINT WRONG: 790m2 irregular hexagon vs text
    90x68ft=568m2 (+39%), stepped NE/NW edges suggest merged adjacent mass (boundary excludes NW 1-story
    building). Held for rematch/re-digitize; do not publish as sited.'
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/06000938.py
model_file: models/oregon/klamath/models-by-gers/78a991e2-ee3b-4926-a783-22f764b2f117.gltf
index: models/oregon/klamath/index.yaml
---

# 06000938 — Bisbee Hotel

229 S. 6th St., Klamath Falls, Klamath County, Oregon.

Status **held** — held: HELD for rematch; manual model in packet, do not publish as sited. Fenestration was on wrong facades (sculptor SW=e0/e2; actually SW front=e4 28.2m, SE=e5): moved 6 tripartite upper + storefronts/hotel door to e4, SE banks to e5, roof slab realigned. FOOTPRINT WRONG: 790m2 irregular hexagon vs text 90x68ft=568m2 (+39%), stepped NE/NW edges suggest merged adjacent mass (boundary excludes NW 1-story building). Held for rematch/re-digitize; do not publish as sited.. GERS `78a991e2-ee3b-4926-a783-22f764b2f117`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000938.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**06000938 Bisbee Hotel (Klamath Falls) — manual review**

GERS: 78a991e2-ee3b-4926-a783-22f764b2f117

### Evidence (nomination text read + photos viewed)
- Text: 2-story brick 90x68ft, SW storefronts+segmental-arch hotel door, 6 tripartite upper windows, bracketed metal box cornice wrapping SE, patterned Flemish brick, flat roof
- Photos viewed: 2-story brick block, textured upper brick band, projecting bracketed cornice, storefronts/awnings, SE fire escape

### Gaps / simplifications
- Render1 fix: flat-roof fan replaced with slab; wire-brushed brick pattern, bead-and-reel arch and awnings simplified; interior lightwell not modeled
- Height from 2-story proportions/photos; Overture ML heightM 6.69 low

### Footprint
HELD footprint: 790m2 irregular hexagon vs text 90x68ft=568m2 (+39%), stepped NE/NW edges suggest merged adjacent mass (boundary excludes NW 1-story bldg); model stretched to wrong envelope, do not publish as sited

### Iteration
Render1 viewed against photos, largest discrepancies fixed, render2 viewed. Renders: render1, render2. Eave 8.2 m, total 9.2 m, 660 triangles, 100415 bytes. Held: True.

### Independent review (render3, reviewer did not sculpt) — HELD
Cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed. Fenestration was on wrong facades (sculptor SW=e0/e2; actually SW front=e4 28.2m, SE=e5): moved 6 tripartite upper + storefronts/hotel door to e4, SE banks to e5, roof slab realigned. FOOTPRINT WRONG: 790m2 irregular hexagon vs text 90x68ft=568m2 (+39%), stepped NE/NW edges suggest merged adjacent mass (boundary excludes NW 1-story building). Held for rematch/re-digitize; do not publish as sited. Iterations: 3. Output: 100415 bytes, 660 tris, eave 8.2m total 9.2m. Held: True.
