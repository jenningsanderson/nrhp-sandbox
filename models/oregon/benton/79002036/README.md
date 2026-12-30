---
nrhp_ref: '79002036'
nrhp_refs_all:
- '79002036'
name: Bryson, J. R., House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 242 NW 7th St.
gers_id: fe86e118-d706-43c6-8988-f8d72b409c57
status: finished
publishable: true
held_reason: null
lon: -123.2646417
lat: 44.5672517
eave_height_m: 6.8
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002036.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002036.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002036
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
source_script: pipeline/manual/79002036.py
model_file: models/oregon/benton/models-by-gers/fe86e118-d706-43c6-8988-f8d72b409c57.gltf
index: models/oregon/benton/index.yaml
---

# 79002036 — Bryson, J. R., House

242 NW 7th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `fe86e118-d706-43c6-8988-f8d72b409c57`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002036.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- 1912 additions over porches not separately massed
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002036 — Bryson, J. R., House (Corvallis)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/79002036-Text.pdf`, `79002036-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Italianate 2st wood frame shiplap c1882, hipped roof boxed eaves console brackets, 2 brick chimneys, 1-over-1 sash hooded lintels, 1st polygonal bays east+south, east porch coupled square columns, double-leaf entry segmental transom; photos east/south/north elevations, later additions

Model: bespoke `pipeline/manual/79002036.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 235 m2, GERS `fe86e118-d706-43c6-8988-f8d72b409c57`).
Eave 6.8 m, total 8.7 m, roof `hip`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: porch, bay, chimney2, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: 1912 additions over porches not separately massed. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/79002036.py`; packet `models/oregon/by-gers/fe86e118-d706-43c6-8988-f8d72b409c57/model.gltf` +
`metadata.json` (118265 bytes, sha256 a7d05f1265dc…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/79002036-Text.pdf`), nomination photos viewed (`79002036-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: second one-story polygonal bay is on south elevation (Sec7), only east bay was modelled; added south bay. Regenerated bespoke script (no procedural generator), render3 saved: render3.
