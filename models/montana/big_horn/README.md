# Big Horn County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-big_horn-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 28 · sculpt scripts: 26 · packages built: 26 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 28, "finished": 23, "held": 5, "queued": 0, "publishableRefs": 23}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001547](02001547/README.md) | Moncure Tipi | Busby | `88b7274d-8bdb-4a5c-b480-cef6e24bf188` | held | legacy-review-held | — |
| [81000659](81000659/README.md) | Lee Homestead | Decker | `c913ae55-41b3-4f6d-8ce9-6931e79cf087` | finished | unjudged-legacy | — |
| [87001270](87001270/README.md) | Baldwin House | Lodge Grass | `7c626859-6c67-4205-8202-447f54059ce2` | held | unjudged-legacy | — |
| [87001271](87001271/README.md) | Cammock's Hotel | Lodge Grass | `c4ffcbeb-06e4-4b8f-a5c3-9f0bd40e115e` | finished | unjudged-legacy | — |
| [87001272](87001272/README.md) | Chivers Memorial Church | Lodge Grass | `57d59d66-d31d-4a03-9db7-dfd9509ba3df` | finished | unjudged-legacy | — |
| [87001273](87001273/README.md) | Simmonsen's House | Lodge Grass | `94741101-56e2-401f-b2b5-be04963ee77d` | finished | unjudged-legacy | — |
| [87001275](87001275/README.md) | Lodge Grass Merchandise Company Store | Lodge Grass | `fdb5700f-8646-40e1-817b-fe4f3d5601fb` | finished | unjudged-legacy | — |
| [87001277](87001277/README.md) | Ryan's, John, House | Lodge Grass | `eb8d5b95-2e1c-4b56-8bfd-c676777061d0` | finished | unjudged-legacy | — |
| [87001278](87001278/README.md) | Pease's, George, Second Store | Lodge Grass | `5e7688f6-6879-496d-b19e-785986c09f72` | held | unjudged-legacy | — |
| [87001279](87001279/README.md) | Sharp's, Jay, Store | Lodge Grass | `da120811-1781-4a6a-947d-72cfd07ff899` | finished | unjudged-legacy | — |
| [87001280](87001280/README.md) | Stevens, Dominic, House | Lodge Grass | `7e84ab0e-ec31-4d5d-ba66-22dafa413891` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [90001214](90001214/README.md) | St. Xavier Mission Church and Rectory | St. Xavier | `e9a533dd-86d1-4440-8fcc-5e496112ea85` | finished | unjudged-legacy | — |
| [91000368](91000368/README.md) | Burke, Thomas H., House | Hardin | `bc1395f3-e5ff-4823-8685-15eb7281528f` | finished | unjudged-legacy | — |
| [91000369](91000369/README.md) | First Baptist Church | Hardin | `f5cabf53-a82d-4372-a2a8-9d1ebbdc057e` | finished | unjudged-legacy | — |
| [91000370](91000370/README.md) | Ebeling, William, House | Hardin | `d4aa69b6-5e9f-4a3a-a6bf-499705f62242` | finished | unjudged-legacy | — |
| [91000371](91000371/README.md) | Boyum, John, House | Hardin | `99c568ec-4dae-4231-bddb-1938cbab10ca` | finished | unjudged-legacy | — |
| [91000372](91000372/README.md) | Sullivan Rooming House | Hardin | `f4c610a6-cb3e-4819-8491-2ec6257b1754` | finished | unjudged-legacy | — |
| [91000373](91000373/README.md) | Ping, J. J., House | Hardin | `28533ac0-ec21-40f6-87d3-0d01d14af3db` | finished | unjudged-legacy | — |
| [91000374](91000374/README.md) | Eder, Charles S., House | Hardin | `0fdda678-7466-4b1a-85fa-10ea1d2ed626` | finished | unjudged-legacy | — |
| [91000376](91000376/README.md) | Haverfield Hospital | Hardin | `4df7ab9f-66e3-4068-a661-975fed883c89` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [91000377](91000377/README.md) | Kopriva, Francis, House | Hardin | `b51305c3-3919-4525-858a-b8dd101392db` | finished | legacy-review-publishable | — |
| [91000378](91000378/README.md) | Reno Apartments | Hardin | `bded8cdd-af32-4da5-a4f9-5cd40a8a5404` | finished | unjudged-legacy | — |
| [91000379](91000379/README.md) | St. Joseph Catholic Church | Hardin | `bb2b8eb7-f664-4d01-bf8b-329f3270d59c` | finished | unjudged-legacy | — |
| [91000380](91000380/README.md) | Sullivan, James J., House | Hardin | `ba3a2eb3-eeb2-415a-941b-2b11e08275e3` | finished | unjudged-legacy | — |
| [91000381](91000381/README.md) | Tupper, J. S., House | Hardin | `11816589-ff5f-4d38-9538-005ec86dde66` | finished | unjudged-legacy | — |
| [91001940](91001940/README.md) | Camp Four | Fort Smith | `b19c43ad-2a21-4699-bfd0-6a38e02b8555` | finished | unjudged-legacy | — |

## Census refs without a sculpt script yet

- 87001276  — status held, held: No defensible footprint in latest Overture 2026-12-16.0: nearest candidates are Helen Street houses (223 N Helen inside 29ac1998); square poured-concrete jail footprint absent. Held unmatched census entry, no model file.
- 87001281  — status held, held: Nearest claimed by Simmonsen/Stevens; remaining George St candidates addressed 10/14, thin or non-convergent. Held census, no model file.
