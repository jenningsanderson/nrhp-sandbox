---
nrhp_ref: '91000065'
nrhp_refs_all:
- '91000065'
name: Isom, Mary Frances, Cottage
state: oregon
county: Tillamook
county_slug: tillamook
city: Nehalem
address: 37465 Beulah Reed Rd., Neahkahnie Beach
gers_id: 8567c195-0ec1-4ef0-a51f-2877b03472c2
status: held
publishable: false
held_reason: Footprint 354m2 vs 1307sqft cottage living area; merges decks/terraces or adjacent volume,
  needs rematch
lon: -123.9427256
lat: 45.7286062
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000065
quality:
  verdict: held
  held_reason: Footprint 354m2 vs 1307sqft cottage living area; merges decks/terraces or adjacent volume,
    needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 354m2 vs 1307sqft cottage living area; merges
    decks/terraces or adjacent volume, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/91000065.py
model_file: models/oregon/tillamook/models-by-gers/8567c195-0ec1-4ef0-a51f-2877b03472c2.gltf
index: models/oregon/tillamook/index.yaml
---

# 91000065 — Isom, Mary Frances, Cottage

37465 Beulah Reed Rd., Neahkahnie Beach, Nehalem, Tillamook County, Oregon.

Status **held** — held: Footprint 354m2 vs 1307sqft cottage living area; merges decks/terraces or adjacent volume, needs rematch. GERS `8567c195-0ec1-4ef0-a51f-2877b03472c2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 354m2 vs 1307sqft cottage living area; merges decks/terraces or adjacent volume, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 354m2 vs 1307sqft cottage living area; merges decks/terraces or adjacent volume, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000065 — Isom, Mary Frances, Cottage (Nehalem)**

Verdict: HELD — Footprint 354m2 vs 1307sqft cottage living area; merges decks/terraces or adjacent volume, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Arts&Crafts 1.5st shingled cottage, jerkinhead roof shed dormer, projecting mullioned bay, large hip entry porch, rear gabled wing, stone fireplace; distant coastal photo

Model: bespoke `pipeline/manual/91000065.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 354 m2, GERS `8567c195-0ec1-4ef0-a51f-2877b03472c2`).
Eave 3.6 m, total 6.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx+2,b.cy,7.4,s=1.1); gablet(b,FRONT,t=0.5,w=3.6,h0=3.4,h=6.2)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/91000065.py`; packet `models/oregon/by-gers/8567c195-0ec1-4ef0-a51f-2877b03472c2/model.gltf` +
`metadata.json` (87297 bytes, sha256 f8dded9a5436…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; shed dormer widened, stone chimney emphasised. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
