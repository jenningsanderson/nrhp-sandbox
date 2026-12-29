# Sanders County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-sanders-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 22 · sculpt scripts: 21 · packages built: 21 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 22, "finished": 20, "held": 2, "queued": 0, "publishableRefs": 20}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100002774](100002774/README.md) | Cougar Peak Lookout | Thompson Falls | `c197e784-6244-46ff-a91d-8092d13c3d87` | finished | finished | — |
| [100006231](100006231/README.md) | Paradise School | Paradise | `1972054f-5a7d-43b1-83cb-4bd93ca55ba4` | finished | finished | — |
| [86002761](86002761/README.md) | IOOF Lodge | Thompson Falls | `75ec4ec6-350d-45da-9b2c-fb962312605e` | finished | finished | — |
| [86002763](86002763/README.md) | Weber's Store | Thompson Falls | `43a3955f-4fee-4e96-b976-1cddea287c7b` | finished | finished | — |
| [86002765](86002765/README.md) | Tourist Hotel | Thompson Falls | `81979e2a-8a9d-488d-b62b-bec588fa9668` | finished | finished | — |
| [86002767](86002767/README.md) | Gem Saloon | Thompson Falls | `c24b2b82-3ff7-4ef6-85e6-734dcb2ffd5f` | finished | finished | — |
| [86002769](86002769/README.md) | Ward Hotel | Thompson Falls | `63880a16-826b-4e3e-ab44-c531b4cc3785` | finished | finished | — |
| [86002771](86002771/README.md) | Ainsworth House | Thompson Falls | `d0e921a2-1940-4140-9597-2d0c09ab400c` | finished | finished | — |
| [86002774](86002774/README.md) | Sanders County Jail | Thompson Falls | `0901ee08-6fe2-4d7c-b571-21555f956355` | finished | finished | — |
| [86002775](86002775/README.md) | Norby House | Thompson Falls | `ec0c1f0f-e6c1-4da3-a8de-3154a24efb5b` | finished | finished | — |
| [86002776](86002776/README.md) | Grandchamp House | Thompson Falls | `421d183d-343d-497d-8cbe-1f19540e9af2` | finished | finished | — |
| [86002777](86002777/README.md) | House at 916 Preston Avenue | Thompson Falls | `fdd49909-8857-4d4a-9ccd-30358b692566` | finished | finished | — |
| [86002778](86002778/README.md) | House at 112 Park Street | Thompson Falls | `62d01dec-72f1-4b6d-9229-b51b16fccadf` | finished | finished | — |
| [86002779](86002779/README.md) | Griffen House | Thompson Falls | `10629857-fd0f-43f9-b9a1-30c610919a35` | held | held | — |
| [86002780](86002780/README.md) | Hoyt House | Thompson Falls | `39ef2e39-f054-4810-ab1a-738b1e4e2c84` | finished | finished | — |
| [86002781](86002781/README.md) | Thayer House | Thompson Falls | `ffde5631-d9a1-44e3-bec4-2bd594e85836` | finished | finished | — |
| [86002782](86002782/README.md) | Rinard House | Thompson Falls | `19b00e6d-9ced-42b6-881a-22a69e56d85d` | finished | finished | — |
| [86002783](86002783/README.md) | Bedard House | Thompson Falls | `e1f3d238-d657-49d5-8f26-b9232a35d748` | finished | finished | — |
| [86002784](86002784/README.md) | Preston House | Thompson Falls | `9d9532b6-6b6f-4e00-be06-32d4bec0eb96` | finished | finished | — |
| [86002785](86002785/README.md) | Northern Pacific Warehouse | Thompson Falls | `c1d88a58-9747-4378-89dc-74951c6a77f9` | finished | finished | — |
| [98001363](98001363/README.md) | Symes Hotel | Hot Springs | `6a21d400-2a3a-4336-ad30-b8a2f4d6dbda` | finished | finished | — |

## Census refs without a sculpt script yet

- 90000990  — status held, held: No defensible footprint in latest Overture 2026-12-16.0: nearest 318m addressed 54 Lower East Fork Road. Held unmatched census entry, no model file.
