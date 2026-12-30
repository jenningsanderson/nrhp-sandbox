---
nrhp_ref: '100001364'
name: Mandan High School
state: north-dakota
county: Morton
city: Mandan
address: 406 4th St.
gers_id: b848b079-d349-4dff-b6dc-c561de14bb6d
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Text-only: primary
  facade/HIGH SCHOOL relief/bracketed cornice and addition chronology not legible; windows sparse on sprawling
  flat-roof complex.'
lon: -100.8960983724
lat: 46.8303764586
eave_height_m: 8.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001364
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Text-only: primary
    facade/HIGH SCHOOL relief/bracketed cornice and addition chronology not legible; windows sparse on
    sprawling flat-roof complex.'
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -100.8960983724
  lat: 46.8303764586
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d00000092f1de07563959c0563a692b406a4740bca13a67553959c0bba3b558406a47406947bb1b553959c0399dbf643e6a47407c485398523959c0f8c19e1b3f6a4740992a1895543959c0eb724a404c6a4740ce6850d9553959c0f72004e44b6a474045f872fa553959c0b573f5be4c6a474010447122553959c0261532fc4c6a4740f1c86999563959c0bc3fdeab566a4740378364a6593959c0d46d3fcf556a47401468661c593959c0b275ba3d526a47406dc7d45d593959c0e8fe452b526a4740cccf0d4d593959c06bf706ba516a47405b9e62305a3959c0a7576f79516a47400d8eed105a3959c077bf65a9506a4740491c68f4593959c0139ed0eb4f6a4740bb4d1311593959c0d73d682c506a474091442fa3583959c0f61acc704d6a4740af5dda70583959c0df0c480c4c6a4740fdb8a239573959c0eba05c644c6a4740fde95097563959c0ff791a30486a4740ce8536a5613959c0c5c9fd0e456a4740272724e3623959c0bb302d454d6a4740e3b2c00d673959c06ec72f174c6a474014121f8e643959c01186a6913b6a474058868263603959c05eefa3bf3c6a4740da92b0ca603959c09e1a796a3f6a474015e7035d563959c07361495e426a474092f1de07563959c0563a692b406a4740
  bbox:
  - -100.8969149
  - 46.8299429
  - -100.8956662
  - 46.83077
publishable: false
---

# 100001364 — Mandan High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Mandan High School complex: 1917 two-story raised-basement red-brick building, flat roof raised parapet, long facade 3rd Ave NW, projecting stairwell, concrete belt courses/coping/sills, south three-bay primary facade with HIGH SCHOOL limestone relief and bracketed cornice, 1924 building and 1954/1966/1977 brick-concrete additions, ribbon windows, massing 1 to 2.5 stories flat roofs. Section 7 read 2026-12-30; Photos PDF not digitized (placeholder), form from text. Garage excluded.

Chosen GERS `b848b079-d349-4dff-b6dc-c561de14bb6d` v1, score 90.0, dist 0.0m,
area 3280.6m2, sources ['OpenStreetMap']. Identity: certain: point-in-footprint score 90.0, name 'Historic Apartments on 4th', 3280.6m2 merged complex footprint; whole complex mass modelled, additions flagged in evidence.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-100.8960983724, 46.8303764586), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.0m, total 9.2m. Eave 8.0m two stories over raised basement; parapet total 9.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Text-only: rectangular floating bands replaced with parapet/belt/base courses following the complex outline and flat-roof slabs at three parapet heights for addition chronology; bracketed cornice, HIGH SCHOOL relief field with letter ticks, entrance piers, projecting stairwell with windows, regular primary-facade rhythm. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
