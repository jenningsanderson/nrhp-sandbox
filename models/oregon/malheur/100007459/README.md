---
nrhp_ref: '100007459'
nrhp_refs_all:
- '100007459'
name: Rex Theater
state: oregon
county: Malheur
county_slug: malheur
city: Vale
address: 240 A St. West
gers_id: 932fe942-731c-406b-a6e1-fc12fc16c4d9
status: held
publishable: false
held_reason: Footprint L-shaped/merged-oversize (30.5m wide, east southern wing undocumented) vs rectangular
  two-story theatre in substitute sources; nomination PDFs .bad/not digitized, not photo-reviewed - needs
  footprint split/rematch and nomination access before publish
lon: -117.2416057
lat: 43.982204
eave_height_m: 8.6
total_height_m: 8.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007459.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007459.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007459
quality:
  verdict: held
  held_reason: Footprint L-shaped/merged-oversize (30.5m wide, east southern wing undocumented) vs rectangular
    two-story theatre in substitute sources; nomination PDFs .bad/not digitized, not photo-reviewed -
    needs footprint split/rematch and nomination access before publish
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: L-shaped footprint 30.5x29.0m/642m2 vs rectangular two-story storefront description;
    west 13.7m block fits theatre, east wing undocumented
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100007459.py
model_file: models/oregon/malheur/models-by-gers/932fe942-731c-406b-a6e1-fc12fc16c4d9.gltf
index: models/oregon/malheur/index.yaml
---

# 100007459 — Rex Theater

240 A St. West, Vale, Malheur County, Oregon.

Status **held** — held: Footprint L-shaped/merged-oversize (30.5m wide, east southern wing undocumented) vs rectangular two-story theatre in substitute sources; nomination PDFs .bad/not digitized, not photo-reviewed - needs footprint split/rematch and nomination access before publish. GERS `932fe942-731c-406b-a6e1-fc12fc16c4d9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007459.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

L-shaped footprint 30.5x29.0m/642m2 vs rectangular two-story storefront description; west 13.7m block fits theatre, east wing undocumented

## Gaps

- HELD: footprint merged/oversize vs rectangular two-story description - east southern wing undocumented in substitute sources, may be neighbouring building merged by OSM/ML footprint; nomination text/photos unavailable (.bad), facade window rhythm/colour inferred from substitute descriptions only, NOT photo-reviewed; Overture height 4.27m contradicted by two-story description, eave 8.6m estimated

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100007459 Rex Theater, Vale — REVIEW**

Status: **HELD**

Evidence: Nomination cache Text/Photos are .bad/not digitized; NPS not fetched; nomination photos NOT viewed - no photo-review claim. Substitute web sources labelled in metadata: Wikipedia citing nomination (1928 two-story rectangular storefront Art Deco, projecting metal marquee c.1931, REX red lettering), Restore Oregon (two-story Art Deco, lighted marquee 1931, masonry/brick, box office), theatre site (rebuilt 1928, art deco). Footprint L-shaped 30.5x29.0m/642m2; west 13.7x29m block modelled as theatre, east southern wing lower/plain undocumented.

Iteration (render1 -> render2, vs photo/substitute): Render1: marquee small, parapet slab deck. Render2: marquee enlarged, parapet walls-only; theatre+marquee vs undocumented annex reads clearly as held merged massing.

Gaps/held: HELD: footprint merged/oversize vs rectangular description, east wing undocumented (possible neighbouring building merged by OSM/ML); facade rhythm/colour inferred from substitutes only; Overture 4.27m contradicted by two-story, eave 8.6m estimated. Needs footprint split/rematch + nomination access.

Script: `pipeline/manual/100007459.py` · Renders: render1, render2

### Iteration 3 — Independent review (reviewer did not sculpt)
Nomination cache Text/Photos are .bad (PNG placeholders, not digitized) - NOT viewed, no photo-review claim; reviewed against labelled substitute sources in metadata/script (Wikipedia citing nomination, Restore Oregon, theatre site) and render2. Largest discrepancies: undocumented east wing given huge invented storefront glazing, marquee front/soffit weak. Fixed: annex openings smaller/plain, upper windows narrower, marquee soffit + taller REX red letter band. Rerun script arg 3, render3 viewed: theatre+marquee vs plain lower wing reads as held merged massing. HELD preserved: L-shaped merged/oversize footprint vs rectangular two-story description, east wing undocumented, nomination unavailable - needs footprint split/rematch + nomination access.

Metadata: iterations=3, independentReview recorded, renders include render3. Held: YES — preserved. Verdict: **held**.
