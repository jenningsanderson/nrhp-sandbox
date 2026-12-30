---
nrhp_ref: 08000119
nrhp_refs_all:
- 08000119
name: Cohn--Sichel House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2205 NW. Johnson St.
gers_id: c242db10-389b-4244-8a5b-e0ae675ac628
status: finished
publishable: true
held_reason: null
lon: -122.69679357777778
lat: 45.528623555555555
eave_height_m: 6.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000119
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/08000119.py
model_file: models/oregon/multnomah/models-by-gers/c242db10-389b-4244-8a5b-e0ae675ac628.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69679357777778
  lat: 45.528623555555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000713d659096ac5ec04bb7dbe4a6c34640e8cc87b196ac5ec04815c5abacc34640642ab3f798ac5ec042e2c391acc34640b20c16f398ac5ec06d4d04bbabc34640230a777899ac5ec05b1025b5abc34640bdce3c6f99ac5ec03ea18d12aac34640827170e998ac5ec050de6c18aac34640ed9a90d698ac5ec0da43b1cba6c34640713d659096ac5ec04bb7dbe4a6c34640
  bbox:
  - -122.6968671
  - 45.5285277
  - -122.6966897
  - 45.528707
  index_anchor_offset_m: 5.51
---

# 08000119 — Cohn--Sichel House

2205 NW. Johnson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c242db10-389b-4244-8a5b-e0ae675ac628`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000119.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Cohn--Sichel House (08000119) — Portland**

- Verdict: **publishable**
- Source: TEXT-ONLY/SUBSTITUTE (labelled): nomination text read; Photos PDF is placeholder, no digitized nomination photos; Oregon SHPO record substitute
- Evidence: 2st+attic Craftsman lap siding hip wide eaves modillions hip dormers each plane, S full-width porch Tuscan posts deck above dormer porch, E bay+red brick chimney; TEXT-ONLY Photos PDF placeholder, SHPO record substitute labelled
- Model: 2 modelled floors, eave 6.6 m, total 11.2 m, hip roof, principal-facade azimuth 180°
- Root: Overture footprint/GERS `c242db10-389b-4244-8a5b-e0ae675ac628`, footprint area 226 m², queue height 5.132884979248047 m / floors 3, match score 79.3 (medium), NRHP point distance 2.1 m
- Bespoke features: porch_front(b,FRONT,0.95,2.1,3.3,5); dormers_front(b,FRONT,1,EAVE,TOTAL); bay_front(b,FRONT,2,EAVE,0.85,2.6); chimneys(b,2,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/08000119.py`, render1, render2, `models/oregon/by-gers/c242db10-389b-4244-8a5b-e0ae675ac628/model.gltf`, `models/oregon/by-gers/c242db10-389b-4244-8a5b-e0ae675ac628/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (TEXT-ONLY: Photos PDF placeholder, SHPO record labelled substitute; no photo review claimed); render2 compared against text.
Largest discrepancy fix: TEXT-ONLY: full-width porch deck/balustrade + dormer porch added per Sec7 (no digitized photos). Regenerated bespoke script (no procedural generator), render3 saved: render3.
