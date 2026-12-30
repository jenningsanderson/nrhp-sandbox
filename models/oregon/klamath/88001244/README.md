---
nrhp_ref: '88001244'
nrhp_refs_all:
- '88001244'
name: Richardson--Ulrich House
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 636 Conger Ave.
gers_id: b7281648-b382-4aa8-a991-d2118ca783d5
status: held
publishable: false
held_reason: Footprint 342m2 bbox26x33m, 3 contributing, merges house with outbuildings/additions vs photo
  massing, needs rematch
lon: -121.7936422
lat: 42.2229587
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001244
quality:
  verdict: held
  held_reason: Footprint 342m2 bbox26x33m, 3 contributing, merges house with outbuildings/additions vs
    photo massing, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 342m2 bbox26x33m, 3 contributing, merges
    house with outbuildings/additions vs photo massing, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/88001244.py
model_file: models/oregon/klamath/models-by-gers/b7281648-b382-4aa8-a991-d2118ca783d5.gltf
index: models/oregon/klamath/index.yaml
---

# 88001244 — Richardson--Ulrich House

636 Conger Ave., Klamath Falls, Klamath County, Oregon.

Status **held** — held: Footprint 342m2 bbox26x33m, 3 contributing, merges house with outbuildings/additions vs photo massing, needs rematch. GERS `b7281648-b382-4aa8-a991-d2118ca783d5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001244.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 342m2 bbox26x33m, 3 contributing, merges house with outbuildings/additions vs photo massing, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 342m2 bbox26x33m, 3 contributing, merges house with outbuildings/additions vs photo massing, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001244 — Richardson--Ulrich House (Klamath Falls)**

Verdict: HELD — Footprint 342m2 bbox26x33m, 3 contributing, merges house with outbuildings/additions vs photo massing, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne/Shingle+Craftsman house, hip/pitched roofs octagonal tower, irregular bays large porch, river-rock foundation/chimney, shed dormers wide eaves; photo low shingled porch

Model: bespoke `pipeline/manual/88001244.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 342 m2, GERS `b7281648-b382-4aa8-a991-d2118ca783d5`).
Eave 5.6 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx-6,b.cy,9.8,s=1.3); gablet(b,FRONT,t=0.35,w=3.2,h0=5.4,h=8.6)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/88001244.py`; packet `models/oregon/by-gers/b7281648-b382-4aa8-a991-d2118ca783d5/model.gltf` +
`metadata.json` (187001 bytes, sha256 55ad03a1d75c…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed; octagonal tower moved to front corner, azimuth to facade. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
