---
nrhp_ref: 07001159
nrhp_refs_all:
- 07001159
name: Roba Ranch, The
state: oregon
county: Crook
county_slug: crook
city: Paulina
address: 66953 Roba Ranch Rd.
gers_id: 5b3335ca-719b-4e61-9f1a-48bdecdbfad3
status: finished
publishable: true
held_reason: null
lon: -120.00165701818182
lat: 44.22698337272727
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001159
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/07001159.py
model_file: models/oregon/crook/models-by-gers/5b3335ca-719b-4e61-9f1a-48bdecdbfad3.gltf
index: models/oregon/crook/index.yaml
anchor:
  lon: -120.00165701818182
  lat: 44.22698337272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000cfc364051a005ec047c9ab730c1d46400564f9041a005ec0ce44227e0f1d4640696e85b01a005ec0ce44227e0f1d4640696e85b01a005ec027d2a2e30f1d4640c84510421b005ec027d2a2e30f1d464093a57b421b005ec0343edd8a0e1d4640cd1319671d005ec0c9fdb38b0e1d464062d3ef671d005ec0e822cf3f0b1d46403a2f04ef1a005ec0bfa3213e0b1d46403a2f04ef1a005ec0dc8882740c1d4640cfc364051a005ec047c9ab730c1d4640
  bbox:
  - -120.0017948
  - 44.2269056
  - -120.0015881
  - 44.2270474
  index_anchor_offset_m: 2.91
---

# 07001159 — Roba Ranch, The

66953 Roba Ranch Rd., Paulina, Crook County, Oregon.

Status **finished**. GERS `5b3335ca-719b-4e61-9f1a-48bdecdbfad3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001159.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07001159 — Roba Ranch, The (Paulina)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/07001159-Text.pdf`, `07001159-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1910 ranch house 1.5st tuff stone Folk Victorian side-gable clipped ends, 6 gable dormers fishscale, full front porch + balcony, 2 brick chimneys, 1950s NE addition; photo stone dormers/balcony

Model: bespoke `pipeline/manual/07001159.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 190 m2, GERS `5b3335ca-719b-4e61-9f1a-48bdecdbfad3`).
Eave 4.6 m, total 7.8 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, dormers, balcony, chim.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/07001159.py`; packet `models/oregon/by-gers/5b3335ca-719b-4e61-9f1a-48bdecdbfad3/model.gltf` +
`metadata.json` (124716 bytes, sha256 2710a26e3ea7…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/07001159-Text.pdf`), nomination photos viewed (`07001159-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: balconies floated as slabs and 3 front dormers/clipped gables were not reading; balconies reduced to single front balcony over porch, porch deepened, azimuth to front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
