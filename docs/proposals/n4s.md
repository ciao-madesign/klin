# Proposal – N4S (Not 4 Sale), P45

Name (owner, 11 Dec 2026): **N4S – Not 4 Sale**: my data is not for sale; it is mine and I decide whether to give it to you. Called "Data Ledger" in the first draft.

Status: **proposed by the owner on 11 Dec 2026; shape and the six open points decided by the owner the same day** (see "Owner decisions"). Nothing is built.

## What it is, in three lines
A Klin sub-project that shows, at the moment it happens, which personal data leaves the browser, who receives it, and what that data is worth **to whoever collects it**. New data and new recipients wait for a one-click consent; everything is recorded on the device, together with where it went, how long it may be kept and how to take it back. An awareness and control tool: no data is sold, nothing is sent to Klin.

## Owner decisions (11 Dec 2026)
1. **Sub-project inside Klin**, under Klin's principles (`PRINCIPLES.md`, `CHARTER.md`), not a separate product.
2. **No data market.** The first idea was a personal data package the user could sell. Dropped: earlier attempts at personal data markets paid individuals very little and mostly closed or changed model (Datacoup, Gener8, Swash, digi.me; to be documented with sources before any public text), and selling would conflict with "privacy first" and "no Klin infrastructure". What remains is **awareness** (learning the economic value of one's data) and **control before the data leaves**.
3. **Prevention, not only repair.** Services such as Incogni or Surfshark act after the fact (requests to data brokers). The ledger acts before the data leaves and makes it traceable from the start.
4. **Same method as Greenweb** for every number: ranges, sources, reliability, a methodology page generated from the same data the code uses.
5. **Name:** N4S – Not 4 Sale.
6. **Only the kind of data is stored**, never the values sent (the email address itself, the street, the date of birth).
7. **Encryption with a simple password.** The owner's reasoning: the ledger holds kinds of data, not the data, and whoever can already read it has very likely got the data itself. Two consequences to state on screen: a forgotten password means a lost ledger (no recovery, nothing kept by Klin); the realistic reader is anyone with access to the computer or the profile, not only someone inside the home network.
8. **Two modes, one switch.** Default: **record only**: N4S records every outgoing kind of data and its recipient, shows a light notice, and lets the data through. With the switch on: **ask first**: new kinds of data and new recipients wait for a one-click consent. (Interpretation of "di default filtra e basta" to confirm with the owner.)
9. **Kinds of data, in this order.** First, personal and sensitive: name, address, location, age or date of birth, sex or gender, origin (nationality, country, place of birth), and the GDPR special categories when a form asks for them (health, religion, political opinion, ethnic origin, sexual orientation). Then: preferences and interests, linked profiles (logins with Google, Apple, Facebook and similar, connected accounts), the rest.
10. **Region and currency:** Italy / European Union by default, like Greenweb; other regions selectable.

## Why it belongs in the browser
Almost all traffic is encrypted (HTTPS). A filter on the home network (a "reverse Pi-hole") sees only **which hosts** are contacted, not **what** is sent; reading the content there would mean breaking encryption, which weakens security and breaks many apps. The browser sees the data in clear, before it is encrypted: form fields, cookies, identifiers, fingerprinting reads. That makes Klin the right place. The system-level idea (other apps, TVs, phones) is the spin-off **N4S Box** (P46, `n4s-box.md`); see "Later, outside Klin".

## What it builds on
| Piece | Where | What the ledger takes from it |
|---|---|---|
| Collection log (P30) | `extensions/attempts-log` | Trackers, third-party cookies, beacons, fingerprinting reads per page |
| Data Footprint Manager (Appendix B, P25, P27) | `extensions/data-footprint` (not started) | Registry of who may hold data; GDPR art. 15, 17, 21 requests. The ledger **is** points 1–4 of Appendix B (detection, classification, registry, detail) and feeds points 5–6 (removal, monitoring) |
| Entity data (P33) | not built | Domain → owning company, the data controller when known |
| Alias registry (P26) | `extensions/alias-registry` | Which alias went to which site |
| Local AI | `extensions/ai-local` (Ollama) | Optional reading of a privacy policy, on request |
| Greenweb (separate project, MIT) | `github.com/ciao-madesign/greenweb` | Coefficient format (`min/mid/max`, source, reliability, `status`), methodology page generated from the data, equivalences, and the destination identification of its Destination Control module |

### Greenweb: what is reused and what is not
Greenweb makes a hidden cost visible (energy, CO₂e); the ledger makes another hidden cost visible (data given away). The **method** is the same and is reused, with credit, under the MIT licence. Greenweb itself is **not changed**: its promise is "only domain and amounts, never content, cookies or forms", and the ledger has to look at what is sent. Mixing the two would break Greenweb's promise. In Klin's dashboard the two sit side by side: "what your browsing costs in energy" and "what the data you give away is worth".

## How it works for the user
1. **When data leaves (record-only mode, default):** a light notice that does not stop anything, for example: "Your email and location went to Example Ltd. To them this is worth about X–Y € a year." Shown only for something new; everything else goes into the ledger silently.
   **Ask-first mode (switch on):** the same notice before sending, with [Allow] [Block] [Always for this site]. Shown **only for something new** (new recipient, or new kind of data to a known one).
2. **Rules instead of repeated questions:** per kind of data and per site or company (allow, block, ask). Same shape as Greenweb's destination rules (ALLOW, BLOCK, REVIEW).
3. **Recipient card:** company, role (the site itself, a service working for it, an independent third party), privacy-policy link, declared retention, how to withdraw consent and ask for erasure. Each field shows its source and date, or "unknown".
4. **Dashboard:** what was given, to whom, and its estimated value; buttons to withdraw consent, prepare a GDPR request (Data Footprint), clear that site's cookies and stored data, find the unsubscribe page.
5. **Periodic summary** (for example monthly): "This month you gave away data worth an estimated X–Y €, to N companies".
6. **Personal data package:** an encrypted export of the ledger that the user keeps. Never uploaded by Klin.

## What is observed (first version, owner decision 9)
- **Form data sent:** the *kind* of field, recognised by the field's type, its `autocomplete` attribute (`name`, `street-address`, `postal-code`, `country`, `bday`, `sex`, `email`, `tel`...), its label and simple patterns. First: name, address, location, age or date of birth, sex or gender, origin, GDPR special categories; also email, phone and payment, which come with the same forms. Values are never stored.
- **Location:** the browser's location permission, and the approximate location every site deduces from the IP address (shown, cannot be held back).
- **Identifiers:** third-party cookies and their lifetime, advertising and tracking parameters in addresses, fingerprinting reads (from P30).
- **Permissions granted to a site:** location, camera, microphone, notifications, contacts.
- **Always leaving, cannot be held back:** the IP address and the basic request details. Shown as such, with their value, so the picture is honest.

### Holding data back until consent: technical note (to test)
Firefox lets an extension read the body of a form submission before it is sent (`webRequest.onBeforeRequest` with `requestBody`) and cancel it, and a blocking listener may wait for an answer (it can return a Promise). That would allow "wait, ask, then send or cancel". To test on Firefox 160 before any promise: timeouts, requests sent by page scripts (`fetch`, beacons), uploads, and sites that break when a request waits.

## How the value is estimated
There is **no single, exact value** for a piece of personal data. The sources measure different things and differ by orders of magnitude. The ledger therefore shows three separate measures, each as a range, and **never adds up different measures**:

| Measure | Question it answers | Kind of source (to collect and verify) |
|---|---|---|
| Value to the collector | How much does a company earn per user from data-driven advertising? | Average revenue per user by region in the annual reports of advertising platforms; OECD work on methods for valuing personal data (2013) |
| Market price | What do data brokers charge for a record of this kind? | Published price lists and studies of data broker prices (for example the Financial Times calculator, 2013: dated) |
| What people ask | How much would people want to be paid to give it away? | Willingness-to-accept studies (for example Acquisti, John and Loewenstein, 2013; Winegar and Sunstein, 2019) |

Rules, copied from Greenweb's coefficients file:
- Every value has `min`, `mid`, `max`, unit, source with link and year, reliability, and `status` (`sourced`, `to_verify`, `assumption`). No unsourced number shown as a fact.
- Values are per kind of data and per year where possible; region and currency selectable.
- The methodology page is generated from the same file and shows every formula.
- The table is public and updatable; each entry carries its date.

Wording: always "worth to whoever collects it", never "what you could earn". One person's data alone is worth little on the market; the value comes from being combined with millions of others. The ledger says so.

**No figure has been checked yet.** Building the table is the first step of the work (step 0) and needs real research against primary sources.

## Where data goes: the background lookup
The owner's idea: each outgoing piece of data starts a lookup of where it ends up, how consent is withdrawn and how long it is kept. Within Klin's rules:
1. **Local first:** entity data (P33), tracker and company datasets bundled and pinned (licences to check: some well-known ones are non-commercial).
2. **Network only when allowed:** fetching a privacy policy or a company's page is a network request made by Klin, so it needs an ADR (CONTRIBUTING). Proposed: off by default; when on, only once per **new** company, cached, through the route the user chose (P32); the energy cost is stated.
3. **Local AI on request:** Ollama reads the fetched policy and extracts controller, retention, withdrawal route. Labelled "read by AI, check it", with the link to the text.
4. **Unknown is a valid answer.** The browser cannot see what a server stores or whom it passes data to later.

## Storage and privacy of the ledger itself
The ledger records kinds of data and recipients, which still say a lot about a life online. Decided: IndexedDB (ADR 0003), on the device only, encrypted with a password the user chooses (decision 7), retention chosen by the user, export and delete all, nothing in private windows unless the user turns it on. Unlike P30 it has to persist, otherwise taking data back later is impossible.

## What it does not do (shown in the extension)
- It does not see other apps, devices or anything outside Klin.
- It does not see what a company stores, combines or sells after receiving the data.
- Values are estimates of what data is worth to others, not money the user can get.
- It cannot guarantee erasure: that depends on the company, identity checks and legal grounds to keep data.
- It does not hide the IP address (that is P32 and Tor).
- It sells nothing and sends nothing to Klin.

## Steps (proposed)
0. **Value table and methodology:** research, `values.json` in Greenweb's format, methodology page. No code in the browser.
1. **Ledger, read only:** observe and record kinds of data and recipients, show value ranges, dashboard. No blocking.
2. **Ask-first mode:** the switch, the notice before sending and the rules; holding a request back, after the technical test above.
3. **Recipient cards and taking back:** links to Data Footprint (GDPR requests, withdrawal under art. 7(3)), cookie and site-data clearing, unsubscribe pages.
4. **Background lookup:** opt-in, with its ADR; local AI reading of policies.
5. **Personal data package:** encrypted export and import.

Folder: `extensions/n4s`. Steps 1 to 3 may later merge into `extensions/data-footprint`; decided when step 1 is built.

## Later, outside Klin
- **System level** (other apps, smart TVs, phones): the **N4S Box** spin-off (P46, `n4s-box.md`), a device in the home network with its own repository (`github.com/ciao-madesign/n4s`). It sees only which hosts are contacted, shares the ledger format, value table and recipient cards with N4S, and can receive N4S's observations over the home network.
- **Data cooperative:** collective bargaining instead of individual selling (an example to study: the MIDATA cooperative, Switzerland). A separate project with its own rules (EU Data Governance Act for data intermediaries). The personal data package of step 5 would be its natural input.

## ADRs to write
- Holding requests back until consent (after the technical test).
- Network lookups for recipient cards (before step 4).
- Password encryption of the stored ledger (before step 1 stores anything).

## Open points
- Decision 8: confirm that "record only" (data goes through, is recorded and noticed) is the meaning of the default.
- Origin of the value figures: step 0, nothing verified yet.
