---
nrhp_ref: '02000214'
nrhp_refs_all:
- '02000214'
name: Billings West Side School
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 415 Broadwater Ave.
gers_id: 16046b49-f21a-47cc-9157-48ece9594f45
status: finished
publishable: true
held_reason: null
lon: -108.52589457391305
lat: 45.77777000434783
eave_height_m: 6.23
total_height_m: 11.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000214
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/02000214.py
model_file: models/montana/yellowstone/models-by-gers/16046b49-f21a-47cc-9157-48ece9594f45.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.52589457391305
  lat: 45.77777000434783
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000017000000c182458fa9215bc0f203fcbf8fe346408266214bb0215bc0fe0ddaab8fe346403b89ad45b0215bc0bece97288ce34640a6e37b90af215bc0e84d452a8ce3464041a84187af215bc02cb1d76086e34640ead04433aa215bc038e9c77086e34640500c7f3caa215bc0b8f7ba568ce34640fdffeed3a7215bc05ff4705d8ce346400f26c5c7a7215bc045f9ddcf84e34640c46977fea3215bc0fe3273dc84e346405f454607a4215bc0952710768ae34640ade52906a3215bc0546694788ae3464095a35b0aa3215bc03b8e1f2a8de34640052bf3fba3215bc0e78fc4268de3464088c4f308a4215bc0258f4c2c95e34640357ee195a4215bc0fb0f9f2a95e34640949d2397a4215bc01366dafe95e3464033ff4355a7215bc042ea76f695e346409e3f6d54a7215bc09c07663b95e346400921d6d1a7215bc07288b83995e346401b47acc5a7215bc053feff498de34640a3247f8ba9215bc0d580f7448de34640c182458fa9215bc0f203fcbf8fe34640
  bbox:
  - -108.5263851
  - 45.7774906
  - -108.5255752
  - 45.778015
  index_anchor_offset_m: 22.16
---

# 02000214 — Billings West Side School

415 Broadwater Ave., Billings, Yellowstone County, Montana.

Status **finished**. GERS `16046b49-f21a-47cc-9157-48ece9594f45`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000214.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, rectangular building with a daylight basement
- arched and pedimented openings, rusticated masonry at the basement level
- flat roof with a detailed cornice
- facade (south elevation) is the original, rectangular, 1909 portion
- Three, one-over-one windows are centered at each story within the two outer bays
- large arched window opening at the second story level

## Gaps

- FOOTPRINT MISMATCH: Overture footprint merges historic east block (x5.6..23.6,y-25.5..29.7) with non-contributing c.1960 L-shaped admin/gymnasium southwest and small east shed; model sculpts historic block only, admin/gym+shed omitted. North-centre footprint strip y29.7..32.4 not in photos, omitted.
- Raised-letter inscriptions (A.D. 1909/BROADWATER/GRADE SCHOOL) represented as limestone panels, no letter geometry.
- Section boundaries 1909/1917/1922 along east/west elevations inferred from text sequence; heights photo-proportioned.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
