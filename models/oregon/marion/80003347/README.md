---
nrhp_ref: '80003347'
nrhp_refs_all:
- '80003347'
name: Windischar's General Blacksmith Shop
state: oregon
county: Marion
county_slug: marion
city: Mount Angel
address: 110 Sheridan St.
gers_id: 7082dc4b-b99a-423f-a016-7ba896d0026b
status: held
publishable: false
held_reason: Footprint 195m2 bbox16x24m vs Sec7 shop+barn 16ft wide x65ft total (~97m2); width contradicted,
  merges adjacent volume, needs rematch
lon: -122.7967615
lat: 45.0677539
eave_height_m: 4.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003347
quality:
  verdict: held
  held_reason: Footprint 195m2 bbox16x24m vs Sec7 shop+barn 16ft wide x65ft total (~97m2); width contradicted,
    merges adjacent volume, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/80003347.py
model_file: models/oregon/marion/models-by-gers/7082dc4b-b99a-423f-a016-7ba896d0026b.gltf
index: models/oregon/marion/index.yaml
---

# 80003347 — Windischar's General Blacksmith Shop

110 Sheridan St., Mount Angel, Marion County, Oregon.

Status **held** — held: Footprint 195m2 bbox16x24m vs Sec7 shop+barn 16ft wide x65ft total (~97m2); width contradicted, merges adjacent volume, needs rematch. GERS `7082dc4b-b99a-423f-a016-7ba896d0026b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003347.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003347 — Windischar's General Blacksmith Shop (Mount Angel)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Blacksmith shop 16x32ft boomtown front longitudinal gable, tongue-groove boards, central sliding door tin canopy, barn+connector rear, forge chimney; photo long shop

Model: bespoke `pipeline/manual/80003347.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 195 m2, GERS `7082dc4b-b99a-423f-a016-7ba896d0026b`).
Eave 4.4 m, total 6.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (porch_cols(b,FRONT,width_frac=0.35,h=2.8,depth=1.4,ncols=2); gablet(b,FRONT,t=0.5,w=4.4,h0=4.2,h=6.9)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003347.py`; packet `models/oregon/by-gers/7082dc4b-b99a-423f-a016-7ba896d0026b/model.gltf` +
`metadata.json` (76754 bytes, sha256 770d9dc0466e…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: DEMOTED by reviewer; invented porch removed (tin canopy only), boomtown front flattened to parapet, sliding-door arch narrowed. Regenerated bespoke script; render3: render3. Verdict: HELD (demoted by reviewer, footprint contradicts nomination).
