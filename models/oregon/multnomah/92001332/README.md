---
nrhp_ref: '92001332'
nrhp_refs_all:
- '92001332'
name: Albee, H. Russell, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3360 SE. Ankeny St.
gers_id: 76f702a8-9901-47d5-9317-6a309d8305a6
status: finished
publishable: true
held_reason: null
lon: -122.62866938947369
lat: 45.52197348421053
eave_height_m: 6.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001332
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001332.py
model_file: models/oregon/multnomah/models-by-gers/76f702a8-9901-47d5-9317-6a309d8305a6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62866938947369
  lat: 45.52197348421053
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000bd7e77e13da85ec0dcf70379d1c24640f80cf2c43da85ec0b3c00de7d0c24640c20a010a3fa85ec0123f106ad0c2464039f9e3ac3ea85ec0436dc08ccec246405da450163ea85ec06110a2c6cec24640d4d74eef3da85ec002f4fbfecdc24640f90f8efe3ca85ec0f645425bcec2464028ab33083da85ec0436dc08ccec246402997c62f3ca85ec0d283ccdfcec24640be3f941e3ca85ec03130e186cec2464017ea55093ba85ec0073b6af1cec2464059c2da183ba85ec0d712f241cfc24640e8de1edf39a85ec0fb16e7b9cfc24640ad50a4fb39a85ec0b90db44cd0c24640fbab6cc438a85ec04852d2c3d0c24640187d602239a85ec094a12aa6d2c246404da48f543aa85ec0c49b9031d2c24640713557723aa85ec094cf3ccad2c24640bd7e77e13da85ec0dcf70379d1c24640
  bbox:
  - -122.6288476
  - 45.5219115
  - -122.6284648
  - 45.5220578
  index_anchor_offset_m: 1.86
---

# 92001332 — Albee, H. Russell, House

3360 SE. Ankeny St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `76f702a8-9901-47d5-9317-6a309d8305a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001332.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001332 — Albee, H. Russell, House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/92001332-Text.pdf` / `92001332-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Colonial Revival brick 2st, hipped roofs 4/12, north symmetrical front, pedimented Doric portico, set-back wings arched openings, Palladian/bow south; photo looking SE.

Model: bespoke `pipeline/manual/92001332.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `76f702a8-9901-47d5-9317-6a309d8305a6` (queue area 278 m2, height 8.3, floors None, score 75.7). Eave 6.8 m, total 8.8 m, 2 modelled storey(s), roof form `hip`, front compass 90deg. Per-edge opening panels and features (portico, arch, chim, band) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/92001332.py`; packet `models/oregon/by-gers/76f702a8-9901-47d5-9317-6a309d8305a6/` (metadata.json + model.gltf only, 178152 bytes, sha256 c6a3f10c51a823ce...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: Doric portico token-sized on long front; two-storey columned portico + cornice band added.

Regenerated from bespoke `pipeline/manual/92001332.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
