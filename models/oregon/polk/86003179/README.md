---
nrhp_ref: '86003179'
nrhp_refs_all:
- '86003179'
name: Polk County Bank
state: oregon
county: Polk
county_slug: polk
city: Monmouth
address: 295 E. Main St.
gers_id: f28a593d-1d26-411d-b3af-8355f1d73ebb
status: held
publishable: false
held_reason: Footprint 670m2 25x27m block vs 22x100ft (204m2) bank; merges adjacent brick buildings, needs
  rematch
lon: -123.2333535
lat: 44.8483325
eave_height_m: 5.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003179.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003179.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003179
quality:
  verdict: held
  held_reason: Footprint 670m2 25x27m block vs 22x100ft (204m2) bank; merges adjacent brick buildings,
    needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 670m2 25x27m block vs 22x100ft (204m2) bank;
    merges adjacent brick buildings, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/86003179.py
model_file: models/oregon/polk/models-by-gers/f28a593d-1d26-411d-b3af-8355f1d73ebb.gltf
index: models/oregon/polk/index.yaml
---

# 86003179 — Polk County Bank

295 E. Main St., Monmouth, Polk County, Oregon.

Status **held** — held: Footprint 670m2 25x27m block vs 22x100ft (204m2) bank; merges adjacent brick buildings, needs rematch. GERS `f28a593d-1d26-411d-b3af-8355f1d73ebb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003179.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 670m2 25x27m block vs 22x100ft (204m2) bank; merges adjacent brick buildings, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 670m2 25x27m block vs 22x100ft (204m2) bank; merges adjacent brick buildings, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86003179 — Polk County Bank (Monmouth)**

Verdict: HELD — Footprint 670m2 25x27m block vs 22x100ft (204m2) bank; merges adjacent brick buildings, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne brick bank 1st 22x100ft, polygonal domed corner tower, Diocletian round-arch entrance, tall sash stone lintels; photo domed tower corner

Model: bespoke `pipeline/manual/86003179.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 670 m2, GERS `f28a593d-1d26-411d-b3af-8355f1d73ebb`).
Eave 5.2 m, total 6.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (band2(b,4.8,5.3,'trim',0.18); bay(b,FRONT,t=0.2,w=2.6,depth=0.7,h0=0.4,h1=4.6)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/86003179.py`; packet `models/oregon/by-gers/f28a593d-1d26-411d-b3af-8355f1d73ebb/model.gltf` +
`metadata.json` (163230 bytes, sha256 578a73c94555…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; corner dome turret moved from floating interior point to front corner, bay glass slab removed, azimuth to front. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
