---
nrhp_ref: '00001427'
nrhp_refs_all:
- '00001427'
name: Villa St. Rose
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 597 N. Dekum St.
gers_id: d423b43a-9f29-4cb5-b485-b0b334399b61
status: held
publishable: false
held_reason: 'HELD independent review: footprint 2073m2 U-plan includes north block beyond nomination
  L-shaped south (35ft) + west (42ft) wings; expected footprint ~1000m2 from 36,000sqft/3-4st - merged
  volume, rematch/split needed'
lon: -122.6724421
lat: 45.5721535
eave_height_m: 10.0
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001427.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001427.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001427
quality:
  verdict: held
  held_reason: 'HELD independent review: footprint 2073m2 U-plan includes north block beyond nomination
    L-shaped south (35ft) + west (42ft) wings; expected footprint ~1000m2 from 36,000sqft/3-4st - merged
    volume, rematch/split needed'
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD independent review: footprint 2073m2 U-plan includes
    north block beyond nomination L-shaped south (35ft) + west (42ft) wings; expected footprint ~1000m2
    from 36,000sqft/3-4st - merged volume, rematch/split needed'
sculpt: sculpt.py
source_script: pipeline/manual/00001427.py
model_file: models/oregon/multnomah/models-by-gers/d423b43a-9f29-4cb5-b485-b0b334399b61.gltf
index: models/oregon/multnomah/index.yaml
---

# 00001427 — Villa St. Rose

597 N. Dekum St., Portland, Multnomah County, Oregon.

Status **held** — held: HELD independent review: footprint 2073m2 U-plan includes north block beyond nomination L-shaped south (35ft) + west (42ft) wings; expected footprint ~1000m2 from 36,000sqft/3-4st - merged volume, rematch/split needed. GERS `d423b43a-9f29-4cb5-b485-b0b334399b61`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001427.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held — HELD independent review: footprint 2073m2 U-plan includes north block beyond nomination L-shaped south (35ft) + west (42ft) wings; expected footprint ~1000m2 from 36,000sqft/3-4st - merged volume, rematch/split needed

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Villa St. Rose (00001427) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 3st brick south wing+central entry bay gable, cupola cast-stone arches copper roof, symmetrical wings parapets Palladian 3rd belt course 12/12 awning windows quoins, courtyard N; footprint 2073m2 complex wings, photos S front
- Model: 3 modelled floors, eave 11.5 m, total 17.3 m, gable roof, principal-facade azimuth 180°
- Root: Overture footprint/GERS `d423b43a-9f29-4cb5-b485-b0b334399b61`, footprint area 2073 m², queue height 16.8 m / floors 4, match score 79.3 (medium), NRHP point distance 1.9 m
- Bespoke features: pediment_front(b,FRONT,EAVE,TOTAL-1.2,0.2,0.8); dome(b,b.cx,b.cy,2.6,TOTAL,TOTAL+2.2); crests(b,FRONT,EAVE,8); arch
- Render1 → render2: Render1 cupola nearly invisible at complex scale; dome enlarged/raised over central bay.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/00001427.py`, render1, render2, `models/oregon/by-gers/d423b43a-9f29-4cb5-b485-b0b334399b61/model.gltf`, `models/oregon/by-gers/d423b43a-9f29-4cb5-b485-b0b334399b61/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: held — HELD independent review: footprint 2073m2 U-plan includes north block beyond nomination L-shaped south (35ft) + west (42ft) wings; expected footprint ~1000m2 from 36,000sqft/3-4st - merged volume, rematch/split needed
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: DEMOTED held: heights corrected toward S wing 35ft/W wing 42ft (EAVE 11.5->10.0,TOTAL 17.3->12.8), cupola placed on S central bay; footprint 2073m2 U-plan includes north block beyond nomination L-shaped S+W wings (~1000m2 expected) - merged/rematch. Regenerated bespoke script (no procedural generator), render3 saved: render3.
