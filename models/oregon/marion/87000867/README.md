---
nrhp_ref: '87000867'
nrhp_refs_all:
- '87000867'
name: Kirk, John W., and Thomas F., House
state: oregon
county: Marion
county_slug: marion
city: St. Paul
address: 4686 Saint Paul Hwy. NE
gers_id: c042f52f-00f7-4a0e-9ea7-96c86f35e4a8
status: held
publishable: false
held_reason: Footprint 342m2 bbox24x22m vs T-plan dwelling ~34x58ft; merges attached outbuildings/windmill
  complex, needs rematch
lon: -122.9664919
lat: 45.2081415
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000867.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000867.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000867
quality:
  verdict: held
  held_reason: Footprint 342m2 bbox24x22m vs T-plan dwelling ~34x58ft; merges attached outbuildings/windmill
    complex, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 342m2 bbox24x22m vs T-plan dwelling ~34x58ft;
    merges attached outbuildings/windmill complex, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/87000867.py
model_file: models/oregon/marion/models-by-gers/c042f52f-00f7-4a0e-9ea7-96c86f35e4a8.gltf
index: models/oregon/marion/index.yaml
---

# 87000867 — Kirk, John W., and Thomas F., House

4686 Saint Paul Hwy. NE, St. Paul, Marion County, Oregon.

Status **held** — held: Footprint 342m2 bbox24x22m vs T-plan dwelling ~34x58ft; merges attached outbuildings/windmill complex, needs rematch. GERS `c042f52f-00f7-4a0e-9ea7-96c86f35e4a8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000867.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 342m2 bbox24x22m vs T-plan dwelling ~34x58ft; merges attached outbuildings/windmill complex, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 342m2 bbox24x22m vs T-plan dwelling ~34x58ft; merges attached outbuildings/windmill complex, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000867 — Kirk, John W., and Thomas F., House (St. Paul)**

Verdict: HELD — Footprint 342m2 bbox24x22m vs T-plan dwelling ~34x58ft; merges attached outbuildings/windmill complex, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Western Farmhouse T-plan 2st 34x58ft, boxed eaves porches, attached woodshed/garage windmill; photo 2st porch front

Model: bespoke `pipeline/manual/87000867.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 342 m2, GERS `c042f52f-00f7-4a0e-9ea7-96c86f35e4a8`).
Eave 6.2 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx,b.cy+3,9.6); gablet(b,FRONT,t=0.5,w=3.0,h0=6.0,h=8.8)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/87000867.py`; packet `models/oregon/by-gers/c042f52f-00f7-4a0e-9ea7-96c86f35e4a8/model.gltf` +
`metadata.json` (152318 bytes, sha256 8513d4d472ac…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; trim bay slab (porch roof) removed, azimuth to north front. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
