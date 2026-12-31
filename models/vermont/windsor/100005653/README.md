---
nrhp_ref: '100005653'
name: Park Street School
state: vermont
county: Windsor
city: Springfield
address: 60 Park St.
gers_id: 0dd50747-ea6b-439e-81f6-7e98719be1f2
status: held
held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted; Stage-5 fix verified
  (substitute sources): projecting central entrance bays with pediments/pilasters on both blocks, round-topped
  windows, connector cornice. Still held: severely merged 3386m2 footprint makes two low sprawling slabs
  with huge blank roof planes, entrance bays and arched windows are miniature slits.'
lon: -72.48504479636364
lat: 43.298892494545456
eave_height_m: 8.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005653.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005653.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005653
quality:
  verdict: HELD
  score: 2.3
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted; Stage-5 fix verified
    (substitute sources): projecting central entrance bays with pediments/pilasters on both blocks, round-topped
    windows, connector cornice. Still held: severely merged 3386m2 footprint makes two low sprawling slabs
    with huge blank roof planes, entrance bays and arched windows are miniature slits.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2
  - 2.5
  - 2.5
  - 3
  - 1.5
footprint_problem: merged/complex footprint incl. gym/auditorium wings; modelled as two main blocks +
  connector + rear wing inside footprint, substitute sources, flagged
sculpt: sculpt.py
anchor:
  lon: -72.48504479636364
  lat: 43.298892494545456
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000380000007f3f468a121f52c0886e51c13ca6454004cead6b0f1f52c052b7b3af3ca645409fa97c740f1f52c060cd018239a6454028486c770f1f52c0ddda786638a645409fd78e980f1f52c0729a4f6738a64540ce7234a20f1f52c0c115f5ee34a64540f443b63d0b1f52c0bbe2f3d434a6454024c852350b1f52c0baa871ca37a64540c5a810340b1f52c00127254e38a6454089319f620b1f52c096e6fb4e38a64540a7785c540b1f52c0100aa58a3da645401e392dd30a1f52c0bd0b4a873da64540bf19ebd10a1f52c075cf15003ea64540547d9d8a0a1f52c0e00f3fff3da64540b357c4550a1f52c0b79091fd3da645408ad816540a1f52c02189038d3ea64540c6dff604091f52c0510da0843ea6454043d3c89d081f52c0278ef2823ea645402b91faa1081f52c0768d96033da645409d4f7864071f52c0cf90e0fc3ca64540f60da727071f52c0a51133fb3ca645401a715c21071f52c057f8e92e3fa6454092efada3051f52c0867c86263fa64540d3b029a1051f52c0c77f812040a64540a5d6a0d4031f52c039c5991540a64540753bfbca031f52c03743609b43a64540161cb9c9031f52c0e3ce3b0444a645405d86ff74031f52c0b94f8e0244a645408d695cee021f52c0665133ff43a645404c91d7de021f52c0e02c25cb49a64540e05ee344051f52c02e2691d849a64540803fa143051f52c0e0e46d5b4aa64540d9fa33cd051f52c033e3c85e4aa64540c7308221061f52c05d6276604aa64540eb1d6e87061f52c01ba1fa624aa6454038b81913071f52c0dadf7e654aa6454097d75b14071f52c004a7e3d649a645406000e143091f52c02821a2e249a645407859b851091f52c02a7b01ac44a64540d878fa52091f52c0bfb0a14044a645401e3691990b1f52c078ea364d44a645407602f5c10d1f52c03024cc5944a645404c8347c00d1f52c0dd0bcc0a45a64540290989b40d1f52c0571b086e49a64540877eb78a0f1f52c05116197849a64540285f75890f1f52c063dd2eea49a64540393d940d101f52c0b6db89ed49a6454051f28f63101f52c0e05a37ef49a64540c2903067111f52c0f29716f549a6454021b07268111f52c05d4e098849a645405b94d920131f52c0c389439149a64540bbb31b22131f52c05ec4d21b49a64540afa93d36131f52c0f09cd26641a64540b5dc3e50131f52c0f09cd26641a645406d16d45c131f52c005ec59c63ca645407f3f468a121f52c0886e51c13ca64540
  bbox:
  - -72.4855568
  - 43.2984873
  - -72.4845502
  - 43.2991454
publishable: false
---

# 100005653 — Park Street School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute: Wikipedia/VT DEC reports 2026-12-30.
- 1895-6 school enlarged 1929-31: two large Classical/Colonial Revival brick blocks joined by recessed connecting wing, two stories + full basement, c.95-121k sq ft.
- Older block three-section facade, projecting central entrance bay with pilasters + triangular pediment, large round-topped windows; 1929 block echoes central bay + sash bays.

## Match decision

confident (named, 2.8m, score 62.2) but severely merged footprint 3386m2. Chosen 0dd50747-ea6b-439e-81f6-7e98719be1f2 score 62.2, dist 2.8m,
area 3386.0m2, Overture height 12.3, name 'Park Street School',
evidence ['dist 2.8m', "name-sim 1.00 'Park Street School'"]. Anchor = footprint ring vertex-mean
(-72.48504479636364, 43.298892494545456), never the NRHP point [-72.48529699999995, 43.29914700000006].
Footprint problem: merged/complex footprint incl. gym/auditorium wings; modelled as two main blocks + connector + rear wing inside footprint, substitute sources, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.6m/hip 11.4m from 2 tall stories; Overture height 12.3m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.00/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 3, footprint_fit 1.5).
Largest discrepancy: Substitute-source merged 3386m2 footprint: two brick blocks read as low sprawling slabs with huge blank roof planes and blank end walls, projecting central entrance bays/pediments/pilasters and round-topped windows absent or miniature.

Stage-5 changes, addressing that discrepancy first: projecting central entrance bays with pediments, entablatures and pilaster columns on both blocks; round-topped arched windows both floors on fronts and blank end walls; connector cornice. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
