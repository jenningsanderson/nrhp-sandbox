---
nrhp_ref: '86000822'
nrhp_refs_all:
- '86000822'
name: Parkdale Ranger Station
state: oregon
county: Hood River
county_slug: hood_river
city: Parkdale
address: Mt. Hood National Forest
gers_id: ef62ae30-22f4-4fa0-8a04-cbd17810f752
status: held
publishable: false
held_reason: 'footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one rooted
  building'
lon: -121.5905874
lat: 45.5193143
eave_height_m: 4.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000822.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000822.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000822
quality:
  verdict: held
  held_reason: 'footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one
    rooted building'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings,
    not one rooted building'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-merged: 1136m2/44x34m covers ranger-station
    ensemble of 8 buildings, not one rooted building independentReview: azimuth to residence front, dormers/stone
    chimney retained; held confirmed (1136m2 ensemble of 8 buildings)'
sculpt: sculpt.py
source_script: pipeline/manual/86000822.py
model_file: models/oregon/hood_river/models-by-gers/ef62ae30-22f4-4fa0-8a04-cbd17810f752.gltf
index: models/oregon/hood_river/index.yaml
---

# 86000822 — Parkdale Ranger Station

Mt. Hood National Forest, Parkdale, Hood River County, Oregon.

Status **held** — held: footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one rooted building. GERS `ef62ae30-22f4-4fa0-8a04-cbd17810f752`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000822.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one rooted building

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one rooted building

## Judge / review summary

Review verdicts: Verdict: Held — footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one rooted building independentReview: azimuth to residence front, dormers/stone chimney retained; held confirmed (1136m2 ensemble of 8 buildings)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000822 — Parkdale Ranger Station (Parkdale)**

Verdict: Held — footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one rooted building

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Parkdale Ranger Station ensemble 8 buildings: office 24x42ft, residence 34x28ft 1.5-story shingled high gable dormers stone chimney, warehouse 60x40, shops; footprint 1136m2 merged complex; photo residence

Model: bespoke `pipeline/manual/86000822.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 1136 m2, GERS `ef62ae30-22f4-4fa0-8a04-cbd17810f752`).
Eave 4.6 m, total/ridge 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
dormer(b,b.cx-3,b.cy-3,5.2,w=1.4,d=1.2,h=1.1); dormer(b,b.cx+3,b.cy-3,5.2,w=1.4,d=1.2,h=1.1); chimney_at(b,b.cx-6,b.cy,9.2,mat='stone',s=1.0). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/86000822.py`; packet `models/oregon/by-gers/ef62ae30-22f4-4fa0-8a04-cbd17810f752/model.gltf` +
`metadata.json` (247066 bytes, sha256 312f998f92d8…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: azimuth to residence front, dormers/stone chimney retained; held confirmed (1136m2 ensemble of 8 buildings).

Render3: render3. Verdict: held. Held reason: footprint-merged: 1136m2/44x34m covers ranger-station ensemble of 8 buildings, not one rooted building.
