---
nrhp_ref: '90000275'
nrhp_refs_all:
- '90000275'
name: Inman, Clarissa McKeyes, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2884 NW. Cumberland
gers_id: b8bbfd56-eed5-4837-9b2c-52d27ea8ea70
status: finished
publishable: true
held_reason: null
lon: -122.71062259375
lat: 45.5286194875
eave_height_m: 7.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000275
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000275.py
model_file: models/oregon/multnomah/models-by-gers/b8bbfd56-eed5-4837-9b2c-52d27ea8ea70.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.71062259375
  lat: 45.5286194875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000010000000925cfe437aad5ec049490f43abc346409ec200787aad5ec0e9825550acc346407973b8567bad5ec0838362d0aec34640d8d1dd1a7dad5ec0eedd301baec34640a895f8927cad5ec0c0ef3a76abc346403d0d18247dad5ec0f64ab43fabc34640612e4e217cad5ec0878d0d38a6c34640cdb62e907bad5ec05232946ea6c34640621ae1487bad5ec070ad9bf7a4c34640271f717e79ad5ec0bd5e5095a5c346408cfbea057aad5ec04b557f29a8c3464098929b9779ad5ec0df42684ea8c34640b6357dd179ad5ec0bb383b63a9c34640f2dd9c0079ad5ec0b58f70b5a9c3464063adeb6179ad5ec0a8db7e9eabc34640925cfe437aad5ec049490f43abc34640
  bbox:
  - -122.710763
  - 45.5284719
  - -122.7105104
  - 45.5287724
  index_anchor_offset_m: 2.53
---

# 90000275 — Inman, Clarissa McKeyes, House

2884 NW. Cumberland, Portland, Multnomah County, Oregon.

Status **finished**. GERS `b8bbfd56-eed5-4837-9b2c-52d27ea8ea70`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000275.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Wing hip roofs simplified one hip mass
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000275 — Inman, Clarissa McKeyes, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/90000275-Text.pdf`, `90000275-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Mediterranean/Beaux Arts 2.5st stucco, hipped red clay tile roof central+north/south wings, bilateral plan elegant front portico six fluted Ionic columns two stories entablature/balustrade, balcony above entrance + bowed west balcony, double casements, stair east elevation; photos east portico columns, long stucco wings tile hip

Model: bespoke `pipeline/manual/90000275.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 394 m2, GERS `b8bbfd56-eed5-4837-9b2c-52d27ea8ea70`).
Eave 7.6 m, total 9.8 m, roof `hip`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: columns, balcony, chimney2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Wing hip roofs simplified one hip mass. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/90000275.py`; packet `models/oregon/by-gers/b8bbfd56-eed5-4837-9b2c-52d27ea8ea70/model.gltf` +
`metadata.json` (195600 bytes, sha256 6124ef0e8e36…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000275-Text.pdf`), nomination photos viewed (`90000275-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 showed rear elevation; render azimuth corrected to east portico front and portico moved from south wing to centre of east facade (edge 13) with entablature/balustrade slab per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
