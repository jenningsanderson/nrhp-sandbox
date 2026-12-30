---
nrhp_ref: '93000017'
nrhp_refs_all:
- '93000017'
name: Robbins--Melcher--Schatz Farmstead
state: oregon
county: Clackamas
county_slug: clackamas
city: Tualatin
address: 4875 SW. Schatz Rd.
gers_id: b09df23d-54e0-4519-a216-6ddf82f0d416
status: finished
publishable: true
held_reason: null
lon: -122.72596807272727
lat: 45.357998336363636
eave_height_m: 5.8
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000017
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000017.py
model_file: models/oregon/clackamas/models-by-gers/b09df23d-54e0-4519-a216-6ddf82f0d416.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.72596807272727
  lat: 45.357998336363636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000003b6b5ca475ae5ec07626231dd4ad4640700bf1a375ae5ec0e11e95acd4ad464087a00f3b78ae5ec0341df0afd4ad4640e6bf513c78ae5ec0a6b0f787d2ad4640d40ca9a278ae5ec03b70ce88d2ad464069cc7fa378ae5ec089134ec1d0ad46402f4a75a675ae5ec03615f3bdd0ad464065ea09a675ae5ec0c4115ac5d1ad46407242d77473ae5ec006d3d5c2d1ad464048c3297373ae5ec02228c819d4ad46403b6b5ca475ae5ec07626231dd4ad4640
  bbox:
  - -122.7261132
  - 45.3579328
  - -122.7257965
  - 45.3580532
  index_anchor_offset_m: 2.46
---

# 93000017 — Robbins--Melcher--Schatz Farmstead

4875 SW. Schatz Rd., Tualatin, Clackamas County, Oregon.

Status **finished**. GERS `b09df23d-54e0-4519-a216-6ddf82f0d416`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000017.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint identified as barn by dimensions, not farmhouse; other 6 contributing buildings not in this packet
- Unseen elevations undocumented

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000017 — Robbins--Melcher--Schatz Farmstead (Tualatin)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Farmstead 7 contributing; matched footprint 24.8x13.3m/260m2 matches BARN 78x46ft (23.8x14m), 2st, eaves19ft, ridge41ft, gothic gambrel roof, hipped louvered cupola+rooster vane, board siding red paint evident, wagon doors opposite long sides; house is separate 41x17ft. Photos: barn gambrel/cupola, house hip porch

Model: bespoke `pipeline/manual/93000017.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 260 m2, GERS `b09df23d-54e0-4519-a216-6ddf82f0d416`).
Eave 5.8 m, total 12.5 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: roof form/centering, feature placement, chimney/dormer seating, band/porch proportions checked against photos and adjusted.
Renders: render1,
render2.

Gaps: Footprint identified as barn by dimensions, not farmhouse; other 6 contributing buildings not in this packet; Unseen elevations undocumented.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/93000017.py`; packet `models/oregon/by-gers/b09df23d-54e0-4519-a216-6ddf82f0d416/model.gltf` +
`metadata.json` (73977 bytes, sha256 17dd42de346ad364…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/93000017.py`: cupola was a token box on the gambrel ridge; enlarged louvered cupola with hipped cap and added the opposite long-side wagon door documented in Section 7. Regenerated; render3 viewed (render3). Verdict: Publishable.
