---
nrhp_ref: '87002513'
nrhp_refs_all:
- '87002513'
name: First Methodist Episcopal Church and Parsonage
state: montana
county: Dawson
county_slug: dawson
city: Glendive
address: 209 N. Kendrick
gers_id: e551b3e8-ad4e-400d-8a94-a032f6847775
status: held
publishable: false
held_reason: Single irregular 148m2 footprint cannot contain Gothic church + 1958 addition + Craftsman
  parsonage (2 contributing buildings); sculpted church only, held pending rematch.
lon: null
lat: null
eave_height_m: 5.6
total_height_m: 11.37
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002513
quality:
  verdict: legacy-review-held
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict HELD recorded in judge_summary; no rubric scores and no JUDGE.md, so sculpting package verdict is UNJUDGED. Status field is separate.'
  held_reason: Single irregular 148m2 footprint cannot contain Gothic church + 1958 addition + Craftsman
    parsonage (2 contributing buildings); sculpted church only, held pending rematch.
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: HELD. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/,
    pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/87002513.py
    rooted in Overture footprint/GERS, no generic generator, no photo textures.'
sculpt: sculpt.py
source_script: pipeline/manual/87002513.py
model_file: models/montana/dawson/models-by-gers/e551b3e8-ad4e-400d-8a94-a032f6847775.gltf
index: models/montana/dawson/index.yaml
---

# 87002513 — First Methodist Episcopal Church and Parsonage

209 N. Kendrick, Glendive, Dawson County, Montana.

Status **held** — held: Single irregular 148m2 footprint cannot contain Gothic church + 1958 addition + Craftsman parsonage (2 contributing buildings); sculpted church only, held pending rematch.. GERS `e551b3e8-ad4e-400d-8a94-a032f6847775`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002513.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: HELD. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/87002513.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87002513 manual model review**

Verdict: HELD. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/87002513.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

Brick Gothic church parapeted gables crenelated tower arched windows. Render1 slope crenellation removed render2. Single 148m2 hexagon cannot hold church+1958 addition+parsonage: held, church only.

Iterations: 2 (render1 viewed vs nomination photos, largest discrepancies fixed, render2 viewed). Painter-sort artifacts in PNG are renderer, not glTF geometry.

Independent review tranche 2 (reviewer did not sculpt; cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed and iterated): HELD (unchanged). Azimuth to SW front/tower photo view, front triplet replaced by large arched stained window on nave west face (was floating at footprint vertex), phantom front door removed (entry in tower), tower louvers paired narrow slits, buttresses stepped/attached, side windows moved onto walls and limited to footprint, nave/transept roofs shrunk. Remaining: single hexagon cannot hold church+addition+parsonage; both not modeled. Iterations: 3.
