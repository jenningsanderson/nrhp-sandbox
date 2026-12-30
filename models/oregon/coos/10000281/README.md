---
nrhp_ref: '10000281'
nrhp_refs_all:
- '10000281'
name: Egyptian Theatre
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 229 S. Broadway
gers_id: c2875d22-8f9c-4035-9900-a5752f14675b
status: held
publishable: false
held_reason: Footprint 3571m2 merged-block rectangle (76.9m front) vs 7-bay theatre facade; wrong/merged,
  held pending rematch.
lon: null
lat: null
eave_height_m: 11.2
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000281
quality:
  verdict: held
  held_reason: Footprint 3571m2 merged-block rectangle (76.9m front) vs 7-bay theatre facade; wrong/merged,
    held pending rematch.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **HELD — Footprint 3571m2 merged-block rectangle (76.9m front)
    vs 7-bay theatre facade; wrong/merged, held pending rematch.'
sculpt: sculpt.py
source_script: pipeline/manual/10000281.py
model_file: models/oregon/coos/models-by-gers/c2875d22-8f9c-4035-9900-a5752f14675b.gltf
index: models/oregon/coos/index.yaml
---

# 10000281 — Egyptian Theatre

229 S. Broadway, Coos Bay, Coos County, Oregon.

Status **held** — held: Footprint 3571m2 merged-block rectangle (76.9m front) vs 7-bay theatre facade; wrong/merged, held pending rematch.. GERS `c2875d22-8f9c-4035-9900-a5752f14675b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000281.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **HELD — Footprint 3571m2 merged-block rectangle (76.9m front) vs 7-bay theatre facade; wrong/merged, held pending rematch.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**10000281 Egyptian Theatre — manual review (Oregon tranche1 sculpt 3/5)**

Verdict: **HELD — Footprint 3571m2 merged-block rectangle (76.9m front) vs 7-bay theatre facade; wrong/merged, held pending rematch.**
GERS: c2875d22-8f9c-4035-9900-a5752f14675b · Coos Bay, Coos County · 229 S. Broadway
Sources: nomination Text+Photos PDFs fetched cache-first sequentially (2s pauses, no 429) into
`conflation/oregon/cache/10000281-Text.pdf` / `10000281-Photos.pdf`; pdftotext description read;
photo pages pdftoppm-rendered and viewed (Photos PDF is placeholder; exterior photos inside Text PDF viewed).
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000281.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000281.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/10000281
Script: `pipeline/manual/10000281.py` (bespoke, _oregon_builder footprint-rooted, 90001204 pattern).
Packet: `models/oregon/by-gers/c2875d22-8f9c-4035-9900-a5752f14675b/metadata.json` + `model.gltf` only. Manifest not edited (coordinator).

Evidence:
- Text: east front 3 stories/west fly loft 4, raked marquee full front, vertical neon sign, 7 infilled windows above marquee, ashlar battered walls, gorge cornice, center box office
- Photos viewed: Egyptian interior pharaohs/frieze (exterior photo pages in Text are interior/detail); exterior form from text

Footprint fit: Footprint 46.1x76.9m/3571m2 rectangle is merged block: east front 76.9m contradicts 7-window theatre front. Model evidence-scale rooted; held pending rematch.
Match: confidence high, distance 0.0m, area 3571m2, evidence ['NRHP point inside footprint', 'exact Overture address inside/on footprint', 'name similarity 1.00'].

Iterations (2):
Render1 marquee/sign small. Render2 both enlarged. HELD merged footprint.
Renders: render1, render2 in this directory.
Note: shared render() is painter's-algorithm preview; diagonal roof/wall triangles can
cover openings in PNG that are correctly placed in glTF.

Remaining gaps:
- Exterior not photo-verified (nomination photos interior); front width inferred ~30m from 7 bays; sign lettering not modelled

### Independent review (render3)
Reviewer did not sculpt this model. Cache-first: read cached nomination text/description and viewed cached photo sheets + render2 (no new fetch).
Exterior text-only (nomination photos interior, viewed); largest discrepancy vs text: flat front lacking battered piers/marquee rake. Fix: stone front piers between 7 infilled windows, trim marquee fascia, raked upper marquee slab, gorge-cornice trim band. Render3 viewed. HELD STAYS: merged-block footprint 3571m2/76.9m front vs 7-bay facade, held pending rematch; metadata held flag verified.
Iterations: 3. Renders: render1, render2, render3. Metadata iterations=3.
