---
nrhp_ref: '97000898'
nrhp_refs_all:
- '97000898'
name: Cunha, Joseph, Farmstead
state: oregon
county: Umatilla
county_slug: umatilla
city: Echo
address: 33263 Oregon Trail Rd.
gers_id: d41beb04-1dbb-4af0-848e-adcce68cd2fd
status: held
publishable: false
held_reason: 'footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings'
lon: -119.2026266
lat: 45.7413495
eave_height_m: 6.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000898.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000898.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000898
quality:
  verdict: held
  held_reason: 'footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-merged: 504m2/31x31m covers farmstead complex
    of 14 contributing buildings independentReview: wrap porch/bay narrowed, chimney total corrected,
    azimuth to front; held confirmed (504m2 farmstead complex)'
sculpt: sculpt.py
source_script: pipeline/manual/97000898.py
model_file: models/oregon/umatilla/models-by-gers/d41beb04-1dbb-4af0-848e-adcce68cd2fd.gltf
index: models/oregon/umatilla/index.yaml
---

# 97000898 — Cunha, Joseph, Farmstead

33263 Oregon Trail Rd., Echo, Umatilla County, Oregon.

Status **held** — held: footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings. GERS `d41beb04-1dbb-4af0-848e-adcce68cd2fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000898.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings

## Judge / review summary

Review verdicts: Verdict: Held — footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings independentReview: wrap porch/bay narrowed, chimney total corrected, azimuth to front; held confirmed (504m2 farmstead complex)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000898 — Cunha, Joseph, Farmstead (Echo)**

Verdict: Held — footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Cunha farmstead 14 contributing: main 2-story Queen Anne house hip+intersecting gables corbelled branded chimney, wrap porch balcony, boxed bay, cook house/garages/water tower/outbuildings; footprint 504m2 merged complex

Model: bespoke `pipeline/manual/97000898.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 504 m2, GERS `d41beb04-1dbb-4af0-848e-adcce68cd2fd`).
Eave 6.6 m, total/ridge 10.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=3.4,h0=6.2,h=10.0); chimney_at(b,b.cx+4,b.cy,11.0,s=1.0). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/97000898.py`; packet `models/oregon/by-gers/d41beb04-1dbb-4af0-848e-adcce68cd2fd/model.gltf` +
`metadata.json` (227306 bytes, sha256 b79fa6d94572…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: wrap porch/bay narrowed, chimney total corrected, azimuth to front; held confirmed (504m2 farmstead complex).

Render3: render3. Verdict: held. Held reason: footprint-merged: 504m2/31x31m covers farmstead complex of 14 contributing buildings.
