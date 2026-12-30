---
nrhp_ref: '79002050'
nrhp_refs_all:
- '79002050'
name: Reorganized Church of Latter Day Saints
state: oregon
county: Coos
county_slug: coos
city: Myrtle Point
address: 7th and Maple Sts.
gers_id: 74028d85-0f00-44e7-966b-75d68339ef8d
status: held
publishable: false
held_reason: 'footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos'
lon: -124.1397975
lat: 43.0643692
eave_height_m: 5.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002050.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002050.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002050
quality:
  verdict: held
  held_reason: 'footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos'
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos'
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint-fragment: 27m2/4.6x7.3m vs domed church shown
    in photos independentReview: dome/cupola total corrected; held confirmed (27m2 fragment vs domed church)'
sculpt: sculpt.py
source_script: pipeline/manual/79002050.py
model_file: models/oregon/coos/models-by-gers/74028d85-0f00-44e7-966b-75d68339ef8d.gltf
index: models/oregon/coos/index.yaml
---

# 79002050 — Reorganized Church of Latter Day Saints

7th and Maple Sts., Myrtle Point, Coos County, Oregon.

Status **held** — held: footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos. GERS `74028d85-0f00-44e7-966b-75d68339ef8d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002050.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos

## Judge / review summary

Review verdicts: Verdict: Held — footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos independentReview: dome/cupola total corrected; held confirmed (27m2 fragment vs domed church)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002050 — Reorganized Church of Latter Day Saints (Myrtle Point)**

Verdict: Held — footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Reorganized LDS domed church: oculus cupola ogee dome finial, louvered monitors bell-cast eaves, rounded south end projecting square bays peaked roofs; footprint 27m2 fragment vs dome in construction photo

Model: bespoke `pipeline/manual/79002050.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 27 m2, GERS `74028d85-0f00-44e7-966b-75d68339ef8d`).
Eave 5.0 m, total/ridge 10.5 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: footprint clearly wrong/merged/fragment vs nomination (see verdict); model exists but must be excluded from manifest.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
turret(b,b.cx,b.cy,r=2.4,h=6.4,spire=3.4,n=14). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/79002050.py`; packet `models/oregon/by-gers/74028d85-0f00-44e7-966b-75d68339ef8d/model.gltf` +
`metadata.json` (50356 bytes, sha256 6721091ec8ed…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: dome/cupola total corrected; held confirmed (27m2 fragment vs domed church).

Render3: render3. Verdict: held. Held reason: footprint-fragment: 27m2/4.6x7.3m vs domed church shown in photos.
