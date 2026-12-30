---
nrhp_ref: '84000486'
nrhp_refs_all:
- '84000486'
name: Warnock, William P., House
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 501 S. 5th St.
gers_id: 1ed4b4cc-cbdb-4279-86c1-5dfcb368d250
status: held
publishable: false
held_reason: Footprint 348m2 bbox19x27m merges house with attached garage/additions visible in photo,
  needs rematch
lon: -117.2700011
lat: 45.420939
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000486.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000486.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000486
quality:
  verdict: held
  held_reason: Footprint 348m2 bbox19x27m merges house with attached garage/additions visible in photo,
    needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 348m2 bbox19x27m merges house with attached
    garage/additions visible in photo, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/84000486.py
model_file: models/oregon/wallowa/models-by-gers/1ed4b4cc-cbdb-4279-86c1-5dfcb368d250.gltf
index: models/oregon/wallowa/index.yaml
---

# 84000486 — Warnock, William P., House

501 S. 5th St., Enterprise, Wallowa County, Oregon.

Status **held** — held: Footprint 348m2 bbox19x27m merges house with attached garage/additions visible in photo, needs rematch. GERS `1ed4b4cc-cbdb-4279-86c1-5dfcb368d250`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000486.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 348m2 bbox19x27m merges house with attached garage/additions visible in photo, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 348m2 bbox19x27m merges house with attached garage/additions visible in photo, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84000486 — Warnock, William P., House (Enterprise)**

Verdict: HELD — Footprint 348m2 bbox19x27m merges house with attached garage/additions visible in photo, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st balloon-frame farmhouse rectangular+ell, wrap veranda square columns, 3 end gables 2 dormers inset illusion; photo gabled front porch+garage

Model: bespoke `pipeline/manual/84000486.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 348 m2, GERS `1ed4b4cc-cbdb-4279-86c1-5dfcb368d250`).
Eave 6.6 m, total 10.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.68,w=3.0,h0=6.2,h=9.8); chimney_at(b,b.cx,b.cy+3,10.6)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/84000486.py`; packet `models/oregon/by-gers/1ed4b4cc-cbdb-4279-86c1-5dfcb368d250/model.gltf` +
`metadata.json` (157470 bytes, sha256 177b68cb7338…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; azimuth flipped to wrap-veranda front. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
