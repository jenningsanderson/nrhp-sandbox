---
nrhp_ref: '84000121'
nrhp_refs_all:
- '84000121'
name: Holmes, Gustavus, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 682 34th St.
gers_id: 9d042ae5-dce8-49e0-9b3e-2052370b2b4a
status: finished
publishable: true
held_reason: null
lon: -123.8054829
lat: 46.1906806
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000121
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
source_script: pipeline/manual/84000121.py
model_file: models/oregon/clatsop/models-by-gers/9d042ae5-dce8-49e0-9b3e-2052370b2b4a.gltf
index: models/oregon/clatsop/index.yaml
---

# 84000121 — Holmes, Gustavus, House

682 34th St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `9d042ae5-dce8-49e0-9b3e-2052370b2b4a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000121.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Tower angle approximated axis-aligned corner
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84000121 — Holmes, Gustavus, House (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/84000121-Text.pdf`, `84000121-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Queen Anne/Eastlake massive, oriented west, balloon frame varied horizontal/vertical/diagonal wood sheathing, belt courses, projecting bays/towers, square tower NW corner at 45deg elongated hipped roof complementing main hip+gables composition shingle, slanted oriel SW tented roof, west gable above porch, 2 tall chimneys; photos NW/SW tower+bays+porch

Model: bespoke `pipeline/manual/84000121.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 186 m2, GERS `9d042ae5-dce8-49e0-9b3e-2052370b2b4a`).
Eave 7.0 m, total 10.8 m, roof `hip`, floors/opening rows 2,
front azimuth ~270deg. Features written in script: tower, porch, bay, band, chimney2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Tower angle approximated axis-aligned corner. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/84000121.py`; packet `models/oregon/by-gers/9d042ae5-dce8-49e0-9b3e-2052370b2b4a/model.gltf` +
`metadata.json` (120895 bytes, sha256 f7a1fafcde94…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/84000121-Text.pdf`), nomination photos viewed (`84000121-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: slanted oriel bay with tented roof on SW corner (Sec7/photo) was missing; oriel added opposite NW square tower. Regenerated bespoke script (no procedural generator), render3 saved: render3.
