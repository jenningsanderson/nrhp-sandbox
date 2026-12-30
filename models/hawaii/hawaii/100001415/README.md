---
nrhp_ref: '100001415'
name: Teiji Yamatsuka Store
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-3590 Mamane St.
gers_id: 3c8eeefa-501b-4f19-88bc-ee73160498de
status: finished
held_reason: null
lon: -155.4682611
lat: 20.079337925
eave_height_m: 4.2
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001415
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 6c01d218-1250-4736-b9c9-7dcbe2662e3b
  judge_agent: 3e502f40-10d8-4cc6-9d80-1776b2edf474
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.4682611
  lat: 20.079337925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e2a5e551fb6e63c0f464485f521434405e937f77fc6e63c06a053c1f541434406af981abfc6e63c0dfc4909c4c143440ed0be885fb6e63c03fa5efda4a143440e2a5e551fb6e63c0f464485f52143440
  bbox:
  - -155.4683435
  - 20.0792672
  - -155.4681787
  - 20.0794086
publishable: true
---

# 100001415 - Teiji Yamatsuka Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

1936 single-story store, 38x48 ft, 1,824 sq ft, false front with elevated center section ('1936 T. Yamatsuka Bldg.' raised letters, not modelled as text) and four symmetrically placed Art Deco pilasters with canted tops, shallow totan pent-roof awning across facade, totan shed roof sloping to rear, concrete foundation, T&G walls Waipio/rear, totan siding Hilo side, shiplap above awning, five-bay facade/two units: plate-glass display windows end bays + slightly left-of-center, recessed canted doorways flanking it (single + double door), paneled kick plates, fixed transoms. Photos in Text PDF viewed (front, sides, rear, aerial). Photos PDF placeholder. Residence behind (makai) is second contributing building.

## Match decision

Chosen 3c8eeefa named 'T. Yamatsuka Building' (194.0 m2, point-in-footprint, score 104.6): 15.0x13.0 m rectangle at 169 deg vs documented 38x48 ft (11.6x14.6 m, 169 m2) - close, slightly deep. Residence behind (makai, north) identified as candidate 4325bb42 (114.0 m2 vs documented 1,212 sq ft=112.6 m2) but NOT modelled here (matched building only, flagged second contributing building).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.

## Palette / heights

Eave 4.2 m, total 6.1 m (evidence in sculpt.py/README above).

## Gaps

Raised-letter sign not modelled (no text geometry). Canted pilaster tops approximated by cap boxes. Awning supports not visible/modelled.

## Judge reviews

# JUDGE — 100001415 Teiji Yamatsuka Store

Independent judge (did not sculpt). Agent identity note: independent judge (did not sculpt); sculptor was a different agent (see README front matter).

Evidence: Nomination Text Section 7 (summary + store narrative, Section 7 pp.5-6) + Photos 1-5 in Text PDF viewed (Mamane facade, Waipio side, Hilo side, Waipio/rear, entry detail). Photos PDF is a placeholder. Second contributing residence behind not modelled (flagged). Render + opposite (rear/Waipio) elevation viewed.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Single-story false-front store, elevated centre section, pent-roof awning, totan shed roof to rear: silhouette reads from facade. Modelled 15.0 m facade x 13.0 m depth vs documented 38x48 ft (11.6x14.6 m) - footprint wider/shallower than stated, as flagged; rear basement level exposed by slope (Photo 4, 7'3" basement) not modelled, rear wall grounded. |
| Openings/bays | 3.5 | Five-bay rhythm correct: plate-glass end bays + slightly left-of-centre display, single + double doors flanking. Doors not recessed/canted with rounded corner posts (Photo 5), transoms reduced to a band, kick plates as plain band; rear 3 windows + 2 corner doors approximate text (1 historic 2x2 + modern sliders + 2 basement doors); Waipio jalousie pair present. |
| Features | 3.0 | Four Art Deco pilasters present but thin with cap-box tops vs prominent canted pilasters in Photo 1; raised-letter '1936 T. Yamatsuka Bldg.' sign - the facade identity - absent; awning supports absent. |
| Materials/color | 3.5 | Cream walls, grey totan roof/awning match colour photos; Hilo-side totan siding vs Waipio/rear T&G vs shiplap above awning not differentiated. |
| Footprint fit | 4.0 | Named footprint matched as exact rectangle, point-in-footprint; dimensions close to 38x48 ft, slightly deep. Residence correctly excluded and flagged. |

Mean: 3.50 — Verdict: **PASS** (pass bar mean>=3.5, none<3, footprint>=3).

Largest discrepancy: Weak pilasters and missing raised-letter sign on the false front, with non-recessed/non-canted entry bays.

Specific fix instructions:
- Thicken pilasters with true canted tops; add raised-letter sign geometry or a documented sign panel on elevated centre section; recess both doorways with canted sides/rounded corner posts and individual transoms/kick panels.
- Differentiate Hilo totan siding from T&G/shiplap; express rear basement level/slope if footprint placement allows.

Regression/detail pass: Window regularity: regular five-bay rhythm, no regression. Silhouette: false-front step present but pilaster caps/sign detail weak; awning panel striping is render panelization, not geometry over-complication.
