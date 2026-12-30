---
nrhp_ref: '79002152'
nrhp_refs_all:
- '79002152'
name: Bunn, John Marion, House
state: oregon
county: Yamhill
county_slug: yamhill
city: Yamhill
address: 285 SW 3rd St.
gers_id: 62d9ce3d-cbe8-4330-b646-86f5f5d607c5
status: held
publishable: false
held_reason: Footprint 55m2 6x9m fragment vs large mansard house in photo/text; fragment only, needs rematch
lon: -123.1894032
lat: 45.338979
eave_height_m: 3.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002152
quality:
  verdict: held
  held_reason: Footprint 55m2 6x9m fragment vs large mansard house in photo/text; fragment only, needs
    rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 55m2 6x9m fragment vs large mansard house
    in photo/text; fragment only, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/79002152.py
model_file: models/oregon/yamhill/models-by-gers/62d9ce3d-cbe8-4330-b646-86f5f5d607c5.gltf
index: models/oregon/yamhill/index.yaml
---

# 79002152 — Bunn, John Marion, House

285 SW 3rd St., Yamhill, Yamhill County, Oregon.

Status **held** — held: Footprint 55m2 6x9m fragment vs large mansard house in photo/text; fragment only, needs rematch. GERS `62d9ce3d-cbe8-4330-b646-86f5f5d607c5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002152.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 55m2 6x9m fragment vs large mansard house in photo/text; fragment only, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 55m2 6x9m fragment vs large mansard house in photo/text; fragment only, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002152 — Bunn, John Marion, House (Yamhill)**

Verdict: HELD — Footprint 55m2 6x9m fragment vs large mansard house in photo/text; fragment only, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Mansard-roof 2st shiplap house, dormers, corner turret-like bay, side porch decks; photo east facade mansard+dormers

Model: bespoke `pipeline/manual/79002152.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 55 m2, GERS `62d9ce3d-cbe8-4330-b646-86f5f5d607c5`).
Eave 3.4 m, total 7.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.3,w=1.6,h0=3.4,h=6.0); gablet(b,FRONT,t=0.7,w=1.6,h0=3.4,h=6.0)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/79002152.py`; packet `models/oregon/by-gers/62d9ce3d-cbe8-4330-b646-86f5f5d607c5/model.gltf` +
`metadata.json` (55508 bytes, sha256 8751bb025102…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; turret spire lowered to mansard scale, azimuth to east facade. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
