# Requirements specification

## Functional

| ID | Requirement | Priority | Acceptance criterion | Test |
|---|---|---|---|---|
| FR-01 | The system shall show all published heritage sites as markers on an interactive map of Akmola Region. | Must | Given 24 published sites, the opened map shows 24 markers at the stored coordinates. | AT-01 |
| FR-02 | The system shall show a site card with name, district, period, description and a link to the source. | Must | Selecting a marker opens a card with all five fields; the link opens the source page. | AT-02 |
| FR-03 | The system shall filter sites by theme and district. | Must | Theme 'nature-legend' and district 'Burabay' return exactly Kenesary Cave and Mount Okzhetpes. | AT-03 |
| FR-04 | The system shall search sites by part of the Kazakh, Russian or English name. | Should | Typing 'bota' or 'бота' returns Botagai Mausoleum. | AT-04 |
| FR-05 | The system shall list sites within a chosen radius, nearest first. | Should | A 5 km search at Mount Okzhetpes returns Okzhetpes, Abylai Khan Glade and Kenesary Cave in this order. | AT-05 |
| FR-06 | The system shall build a route that visits each of 2 to 20 selected sites once. | Must | Every selected site appears exactly once; 0, 1 or 21 sites give a clear error. | AT-06 |
| FR-07 | The system shall let the visitor choose the first site of the route. | Must | With Botagai chosen as the start, Botagai is stop 1. | AT-07 |
| FR-08 | The system shall show the visiting order, total distance and estimated time. | Must | The route panel shows numbered stops, kilometres and hours including visits. | AT-08 |
| FR-09 | The system shall offer ready-made thematic routes. | Should | At least three published routes open on the map without a manual selection of sites. | AT-09 |
| FR-10 | The system shall create a link that reopens a saved route. | Could | Opening the link in a new browser shows the same stops in the same order. | AT-10 |
| FR-11 | The system shall let a signed-in editor add, change and hide sites. | Should | An editor's change appears on the map; a request without sign-in returns 401. | AT-11 |
| FR-12 | The system shall reject invalid site data. | Must | Duplicate ID, coordinates outside the allowed area or a missing source are rejected with a message. | AT-12 |
| FR-13 | The system shall offer the interface in Kazakh, Russian and English. | Should | Changing the language changes all interface texts; no untranslated keys remain. | AT-13 |
| FR-14 | The system shall use road distances and fall back to an estimate when the road service is unavailable. | Must | With OSRM stopped, a route is still returned and is marked as an estimate. | AT-14 |

## Non-functional

| ID | Quality | Requirement | Priority | Test | Method |
|---|---|---|---|---|---|
| NFR-01 | Route quality | On 200 random selections of 10 sites (seed 42), the mean excess over the optimal length is at most 5%. | Must | AT-N01 | scripts/benchmark.py |
| NFR-02 | Performance | The server returns a 10-site route within 2 s for 95% of 100 requests. | Must | AT-N02 | Load test |
| NFR-03 | Performance | The map with 100 markers becomes usable within 3 s in 95% of 20 loads (Fast 4G profile). | Should | AT-N03 | Browser test |
| NFR-04 | Data quality | 100% of published sites have a source link and a recorded check date. | Must | AT-N04 | Database query |
| NFR-05 | Accessibility | The three main screens have no critical automated accessibility errors and work by keyboard. | Should | AT-N05 | axe scan and manual check |
| NFR-06 | Security | All traffic uses HTTPS; passwords are stored only as salted hashes; editor endpoints reject anonymous users. | Must | AT-N06 | Security tests |
| NFR-07 | Privacy | Visitors need no account, and their position is not stored on the server. | Must | AT-N07 | Database and log review |
| NFR-08 | Availability | The service answers at least 99% of checks during a 7-day trial. | Should | AT-N08 | Uptime monitor |
| NFR-09 | Maintainability | Line coverage of catalogue, distance and routing modules is at least 80%. | Should | AT-N09 | pytest-cov in CI |
| NFR-10 | Compatibility | The main scenario works in current Chrome, Firefox and Safari at widths from 360 px. | Should | AT-N10 | Browser matrix |
