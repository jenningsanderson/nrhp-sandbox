---
nrhp_ref: '100007867'
name: Chugwater Soda Fountain
state: wyoming
county: Platte
city: Chugwater
address: 314 1st St.
gers_id: 6715292a-6b07-43bd-bc40-31965edb33f6
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; detail provisional: nomination not digitized; storefront from
  attributed substitute photo, rear/parapet/roof estimated, anchor unverified'
lon: -104.82157962000001
lat: 41.756837399999995
eave_height_m: 4.6
total_height_m: 5.32
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007867.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007867.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007867
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; detail provisional: nomination not digitized; storefront
    from attributed substitute photo, rear/parapet/roof estimated, anchor unverified'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.82157962000001
  lat: 41.756837399999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000006000000c1e61c3c93345ac0ca051d63dde04440ebad81ad92345ac0882afc19dee0444054c8957a96345ac05518b6c1e4e044405338279b97345ac0440f2153e3e04440ea1d13ce93345ac0772167abdce04440c1e61c3c93345ac0ca051d63dde04440
  bbox:
  - -104.8217533
  - 41.7567343
  - -104.8214525
  - 41.7569811
publishable: false
---

# 100007867 - Chugwater Soda Fountain

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures, Mapillary not used. Index/county README are the coordinator's; not
touched here. Status: **PENDING-JUDGE**.

## Evidence

NPS Text+Photos PDFs NOT digitized (1,965-byte placeholders, fetched 2026-12-30). Substitute evidence: Wyoming SHPO summary (1914 commercial building, soda fountain established 1927, Wyoming's oldest operating soda shop, Chugwater's oldest business); Real Food Traveler 2024-06-11 (iconic mint-green brick building on 1st St, tin roof interior); Overture floors=1, area 222.6 m2, 29.6x7.5 m chamfered-corner outline.

## Match decision

Top candidate accepted: point-in-footprint, Overture name exact 'Chugwater Soda Fountain', score 115. Identity strong; form details weak (no nomination).

## Stages

1. Massing: footprint-locked masses + roof form (see sculpt.py STAGE1).
2. Openings/features: doors/windows/identity features (STAGE2).
3. Materials/refinement: trim, bands, palette details (STAGE3). Candidate = stage 3.

## Palette / heights

Mint-green painted brick, cream sign band/cornice, dark flat roof, green awning. Parapet 5.32 m estimated.

## Gaps

- OPENINGS INFERRED: storefront windows/doors, awning, sign band are a labelled estimate for a 1914 commercial block, NOT nomination/photo evidence. Judge should score features/materials accordingly; re-sculpt when nomination digitizes or Mapillary/street imagery is pulled (not pulled this run).

## Stage 5 — judge fix round (2026-12-30, pending re-judge)

Independent judge (stage 3, mean 2.5, HELD; see JUDGE.md) largest
discrepancy: no primary facade evidence, invented storefront/awning,
render hid the facade. Stage-5 fixes, candidate = stage 5
(`rounds/stage-5.gltf`), status **pending-rejudge** (not self-judged):

- Real facade evidence obtained (nomination still not digitized;
  Mapillary pano search within 300 m returned 0): substitute exterior
  photo by Ron Stern, Real Food Traveler 2024-06-11
  (https://www.realfoodtraveler.com/wyomings-chugwater-soda-fountain/),
  corroborated by Travel Wyoming 2023 exterior; evidence note + photo
  in the NPS cache (`100007867-evidence-note.md`,
  `100007867-substitute-exterior.jpg`). Attribution as cited here.
- Storefront rebuilt from that photo AND moved to the correct street
  side (stage 3 had it on the NE rear side; 1st St facade is the SW
  long side): two large display windows flanking a recessed central
  entry with dark door + sidelight, painted SODA FOUNTAIN sign panel
  with letter ticks in the frieze, black-outlined recessed frieze
  panels, black cornice cap and string course, gooseneck lamps along
  the cornice, blank SE end wall with large white sign panel.
- Invented awning on posts and cream sign band/cornice REMOVED (no
  awning in photo evidence; one later photo shows red/white striped
  window awnings, not modelled). Mint-green painted brick lightened,
  brick shadow courses added; black trim/door material.
- Still estimated, labelled: NW portion of street facade, rear and NW
  end openings, parapet height/profile and roof form (flat behind
  parapet assumed). Anchor unverified. Render from street level on the
  1st St facade + SE end.

## Judge reviews

# Independent judge — 100007867 Chugwater Soda Fountain (stage 3)

Independent judge, not the sculptor. NPS Text and Photos PDFs in the cache
are not-digitized placeholders, so there is no Section 7 or nomination photo
to judge against; judged from the substitute evidence recorded in the README
(Wyoming SHPO summary, 2024 travel article, Overture outline) against
`render.png` (stage-3 candidate). Sculpt geometry/code not inspected.
Pass bar (SKILL.md): mean ≥ 3.5, no category < 3, footprint fit ≥ 3.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 2.5 | Long, narrow, one-storey flat-roofed block with parapet is plausible for the footprint, but height, roof form and parapet profile are unverified by any primary evidence; the near-top-down render hides the street facade. |
| Openings | 1.5 | Storefront windows/doors are admittedly inferred, not nomination/photo evidence, and are barely visible in the render (one end window legible; long facade in shadow under the awning). |
| Features | 1.5 | Awning on thin posts and sign band/cornice are invented generic commercial features; no soda-fountain signage, storefront rhythm or chamfered-corner entry is evidenced. Awning posts read as floating. |
| Materials | 3.0 | Mint-green painted brick matches the substitute description in hue, but render is flat green with no brick coursing; cream trim and dark roof are assumed. |
| Footprint | 4.0 | Point-in-footprint with exact Overture name and chamfered-corner outline; anchor unverified. Footprint identity is the only strong element. |

Mean: 2.5 / 5.

Verdict: HELD

Identity flag: Footprint identity strong (exact name/point-in-footprint);
form identity UNVERIFIED — no digitized nomination text or photos. This is
an evidence flag, not a wrong-building flag.

## Largest discrepancy

Absence of primary evidence: the entire street facade — openings, awning,
sign band — is an admitted estimate for a generic 1914 commercial block, and
the render viewpoint does not even show that facade clearly enough to assess
the estimate.

## Fixes

1. Obtain real facade evidence before re-sculpting: digitized nomination when available, Wyoming SHPO file/photos, or Mapillary/street imagery with attribution; record sources in the README.
2. Rebuild storefront bay rhythm, entry position (check the chamfered corner), sign band and awning from that evidence; remove or correct any invented features.
3. Verify parapet height/profile, roof form and any cornice/signage against evidence; add painted-brick coursing so mint green reads as brick, not flat panels.
4. Re-render from street level on the 1st St facade, not near-top-down.
5. Verify anchor against the latest Overture footprint before re-judge.

## Re-judge (stage 5)

Independent critical re-judge, not the sculptor/fixer. Judged stage-5
`render.png` + `sculpt.py` (to separate geometry from render shading)
against the cached substitute evidence: NPS Text/Photos still
not-digitized placeholders; exterior photo by Ron Stern, Real Food
Traveler 2024-06-11, with evidence note/attribution in the NPS cache
(`100007867-evidence-note.md`, `100007867-substitute-exterior.jpg`);
Mapillary search within 300 m returned 0. `candidate.gltf` verified
byte-identical to `rounds/stage-5.gltf` (sha256 fa3aedcc…).

Identity flag: footprint identity STRONG (point-in-footprint, exact
Overture name); form identity only PARTIALLY evidenced — the SE
storefront bay now rests on a 2024 substitute photo, not the
nomination, and the NW street facade, rear and NW end openings,
parapet height/profile and roof form remain estimated. Anchor
unverified. Substitute-evidence flag stands.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 3.0 | Long one-storey parapet block on the correct SW street side now, but parapet 5.32 m, flat roof behind parapet and parapet profile are still estimates; render reads long and squat against the photo's taller storefront bay, and the chamfered corner is not legible. |
| Openings | 3.0 | Two display windows flanking the entry match the photo in position, but they are subdivided into six dark panes where the photo shows single large glazed panes, the entry recess is only ~0.5 m of projecting piers with a flush door versus the photo's deep recessed vestibule, and the NW windows/door plus five rear windows are invented rhythm. |
| Features | 2.5 | Awning correctly removed and sign/frieze/lamps attempted, but the SODA FOUNTAIN panel renders taupe-grey (trim material in sculpt.py, not the photo's mint panel with black outline) with chunky black letter-tick blocks that read as small windows, the SE end sign is likewise grey rather than the photo's large white panel, frieze panels are faint outlines, and gooseneck lamps are token ticks run the full facade length including the unevidenced NW portion. |
| Materials | 3.0 | Mint-green painted brick hue is in the right family (wall colour in code is lighter than the shaded render), black cornice/string course present, but brick coursing is effectively invisible — walls read as flat green panels, not painted brick. |
| Footprint | 4.0 | Exact-name, point-in-footprint chamfered outline, storefront now on the 1st St side; anchor still unverified. |

Mean: 3.1 / 5.

Verdict: HELD

Pass-bar assessment: FAILS — mean 3.1 < 3.5 and Features 2.5 < 3
(Footprint 4.0 ≥ 3 passes). Not passed on the improved storefront
appearance while half the facade/rear form is estimated and the
principal signage reads wrong.

## Largest remaining discrepancy

The evidenced SE bay is present in outline but wrong in its identifying
details — grey sign panel with block ticks instead of a mint
black-outlined SODA FOUNTAIN panel, six-pane display windows instead of
single large panes, shallow entry instead of a deep recess — while the
entire NW half of the street facade and the rear remain invented, with
no nomination evidence behind any of it.

Improved/regressed vs stage 3: clearly improved (mean 2.5 → 3.1); no
category regressed. Per prior fix: (1) real facade evidence obtained —
DONE via attributed substitute photo, nomination still not digitized;
(2) storefront rebuilt and moved to the correct street side, invented
awning/cream band removed — DONE in layout, detail errors above remain;
(3) parapet/roof/cornice verified — PARTIAL: black cornice/string
course from photo, height/roof still estimated, brick coursing added in
code but not legible in render; (4) street-level render — DONE;
(5) anchor verified — NOT DONE.

Regression/detail check: no complexity-without-evidence regression in
the evidenced bay; detail pass fails on sign-panel colour/lettering,
display-window subdivision, entry depth, white end sign rendered grey,
and lamps extended across the unevidenced NW facade. Opening rhythm in
the estimated NW/rear is regular but unevidenced, so regularity is not
evidence.

Concrete next fixes:
1. Make the sign panel mint wall-colour with a black outline frame and
   thinner letterforms/ticks; make the SE end sign actually white.
2. Single large panes for both display windows (remove six-pane
   subdivision); deepen the entry recess to a real vestibule with the
   door set back and sidelight/transom as photographed.
3. Evidence or remove/flag-in-model the NW facade windows/door, rear
   windows and full-length lamp run — SHPO file, later street imagery,
   or nomination when digitized; verify parapet height/profile and
   roof form from the same source.
4. Legible painted-brick coursing at render scale; verify anchor
   against latest Overture.
