<!--
SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
SPDX-License-Identifier: Apache-2.0
-->

# Changelog

All notable changes to the eiraman.tech website, its generator and the kit it serves
(`kit/eiraman-kit.zip`) are documented in this file. The format is based on
[Keep a Changelog 1.1](https://keepachangelog.com/en/1.1.0/), and versions follow the rules in
[community/VERSIONING.md](https://github.com/eiraman/community/blob/main/VERSIONING.md): MINOR for content,
PATCH for fixes. The site version is the `version` field of `manifest.json`; the kit version is
`kit.version` in the same manifest.

The history up to 0.4.0 is reconstructed from the project's activity log, kept by the AI Coordinator
outside this repository. Up to 0.3.0 the site was built from a private repository; this repository was
first published on 25 November 2026. Where the log is not precise, the entry says so.

## [Unreleased]

## [0.17.0] - 2026-12-28

Scope: Change Requests CR-060 and CR-061 of the method project. CR-060: the site said that one-way doors always go to the Human Manager,
while since the Guide 1.0.0-rc.7 every Do reaches the AI Manager (Guide §4, Approvals in the Human Manager's stead, and §5). CR-061,
decided by the Human Manager after a reader's feedback: the site presents the Guide 1.0.0-rc.10, where the approval of the first
mandate, the matters that the mandate reserves to the Human Manager and the acceptance or rejection of the result always reach the Human
Manager, and the AI Manager does not decide them in their stead. Site bump: MINOR (content). Kit bumped to 0.16.0 (MINOR, VERSIONING
§2.4): it bundles the Guide 1.0.0-rc.10 (+it.1) and the registry 0.17.0, which carry an obligation and a new tool refusal; sha256
`a8a8d212…`. Pinned inputs changed: `guide.ref` is the published commit of eiraman/guide 1.0.0-rc.10 (`b6ab23f`, was 1.0.0-rc.9
`784bede`) and `profiles.ref` is the published commit of eiraman/role-profiles 0.17.0 (`3416943`, was 0.16.0 `23b676c`). RFC 0010 of
the Guide is accepted (28 December 2026, before the end of its comment period, 11 January 2027: a deviation recorded in the RFC and in
the Guide changelog). Only the first mandate is reserved: later changes of the mandate are decided by the AI Manager, except a higher
spending cap and any change of what was asked or of the security chosen (known limit declared in RFC 0010). No benefit is claimed: the rule has not been tried on a real project. The version number 0.16.1 was used for a
candidate of CR-060 that was never published: its changes are in this entry.

### Added

- Decisions page (`decisioni.html`, `en/decisions.html`): section "What always reaches you" (IT "Che cosa arriva sempre a te"), with
  the list of Guide rc.10 §4: the approval of the first mandate; the matters that the mandate reserves (with the exception of the
  informative mode for personal data and third parties); the acceptance or rejection of the result; a higher spending cap; any change to
  what was asked; any change to the security chosen; the Vision when the Discovery judge does not return a "convergent" outcome;
  critical information that cannot be assumed. Then: what the Discovery judge is; the AI Manager does not decide what is on the list and
  takes the other decisions, one-way doors included, within the delegation of the mandate; only the first mandate is reserved: later
  changes, delegation and reserved matters included, are decided by the AI Manager and visible in the Manager View; its decisions are
  recorded and visible in the Manager View.
- Versions page (`versioni.html`, `en/versions.html`): release "1.0.0-rc.10" (28 December 2026) with the versions of the components
  (Guide 1.0.0-rc.10 (+it.1), registry 0.17.0, AI Coordinator 0.26.0, AI Manager 0.10.0, `passo.py` 0.12.0, site 0.17.0, kit 0.16.0;
  the others unchanged) and one news item, "What always reaches you", with its limits: the tool checks only the approval of the first
  mandate, does not recognise reserved matters and does not record the acceptance, and does not check that the recorded words are the person's; not tried on a real project; RFC 0010 is
  accepted. The item also says that only the first mandate is reserved.

### Changed

- `guide.ref`: commit `b6ab23f` (full SHA `b6ab23f77483e14b8e3c28290239a89c4accd9cb`), Guide 1.0.0-rc.10 (+it.1); `profiles.ref`:
  commit `3416943` (full SHA `3416943612f3c38e84870561391f82f1a338571e`), registry 0.17.0. Through the pins change: the Guide pages, the
  Role Profile page (description of the AI Manager) and the kit (see `kit/CHANGELOG.md`).
- `generator/build.py`: `SITE_VERSION` 0.17.0, `KIT_VERSION` 0.16.0; the date in `manifest.json` and on the home page is the new
  constant `RC10_DATE`; the Decisions page renders the new section; replacements in the historical map.
- `generator/releases.py`: `LATEST_GUIDE` 1.0.0-rc.10, `RC10_DATE` 2026-12-28 (planned date; `RC9_DATE` stays for the rc.9 release).
- Versions page, intro of rc.9: "It is the current release candidate of the Guide and it is not measured" becomes "It is not measured".
- Decisions page (IT and EN): the line under the title ("Anything that changes what you asked for always reaches you"); the opening
  paragraph (reserved matters always reach the business owner; the other irreversible decisions go to the AI Manager); the "Do" tile,
  title and text; rule E1 (reserved matters always reach the business owner, as business impact); rule E4 (the classifier determines
  whether a choice is a Do, which reaches the AI Manager; in case of disagreement it is escalated to the AI Manager).
- Documents page (`documenti.html`, `en/documents.html`), top level of the pyramid: "Approval: the first mandate; Vision and
  Principles also through the AI Manager" (was "Approval: Vision, Principles, mandate"; Guide §4 and §9).
- Projects page (`progetti.html`, `en/projects.html`), sentence on what a Do is: it now says that at the date of the page's data (25
  November 2026) a Do was a decision taken to the Human Manager, and that today a Do reaches the AI Manager, which decides within the
  mandate or takes it to the Human Manager, except for what always reaches the person (Guide §4 and §5).
- Principles page (`principi.html`, `en/principles.html`): the tile "What cannot be undone ..." and its text.
- Method page (`metodo.html`, `en/method.html`): the "How it works" text; in the table of practices, "What changes" for delegation and
  "Business owner's role" for the mandate row; AI Manager card, "What it does": the list of what always reaches you and that the AI
  Manager does not decide it; introduction of the block: "updated up to rc.10".
- Frameworks page (`framework.html`, `en/frameworks.html`): for delegation, the subtitle, the "cannot be undone" line, the classifier
  sentence, the business owner's role and the Delegate/Do rule; for Scrum, the rule on Decision changes.
- How AI Squads are organised (`squadre.html`, `en/teams.html`), tile on the retrospective and rule 5: a change of a Decision goes,
  with a SWOT, to the AI Manager (Guide §5).
- Quality page (`qualita.html`, `en/quality.html`), rule K7–K9: recurring divergence becomes a Do to review the mandate, through the AI
  Manager (Guide §6).
- Phases page (`fasi.html`, `en/phases.html`): the line under the title (the first mandate and the acceptance of the result stay with
  you), the opening paragraph, the tiles "Discovery" (first mandate; the Vision also through the AI Manager) and "Design and planning"
  (Guide §4 and §8).
- Discovery page (`scoperta.html`, `en/discovery.html`): the decision tile and step 4: with a "convergent" outcome of the judge the AI
  Manager decides the Vision (Guide §8).
- Adoption levels page (`livelli.html`, `en/levels.html`), third step of moving up: title and text (Guide §14.2).
- Functional map (`mappa.html`, `en/map.html`, historical diagram 0.2): the sentence on one-way doors, the label and the accessible
  description of the escalation diagram, the line "Decides" of the Product Owner box, the accessible description of the applicability
  gate and the K9 line of the escalation diagram.

### Removed

- Versions page, intro of rc.9 (IT and EN): "It is the current release candidate of the Guide" ("È la release candidate corrente della
  Guida"), no longer true.
- Decisions page: "What cannot be undone is decided by a person" ("Ciò che non si può annullare lo decide una persona"); "The agent
  team takes the others" ("Le altre sono prese dall'AI Squad"); "Do · the business owner decides" ("Do · decide il responsabile di
  business"); "a classifier determines what is escalated to the business owner" ("stabilisce che cosa sale al responsabile di
  business").
- Principles page: "What cannot be undone is decided by a person" ("Ciò che non si annulla lo decide una persona"); "The AI Squad
  decides the rest" ("Il resto lo decide l'AI Squad").
- Method and Frameworks pages: "Decides what cannot be undone" ("Decide ciò che non si può annullare"); "Cannot be undone: the business
  owner decides" ("Non si può annullare: decide il responsabile di business").
- Teams and Frameworks pages: "Decisions stay with the business owner" ("le Decisioni restano al responsabile di business"); Decision
  changes "escalated to the business owner" ("salgono al responsabile di business").
- Quality page and functional map: repeated divergence as "a topic for the business owner" ("un tema per il responsabile di business";
  "tema al Manager umano").
- Phases page: "the planned decisions remain with a person" ("le decisioni previste restano a una persona").
- Discovery page: "Business owner's decision" as the title of the tile; "The Human Manager approves the Vision or relaunches the
  exploration" as an unconditional step 4.
- Adoption levels page: "Business owner's decision" as the title of the third step; "It is a choice that is not easily undone" ("È una
  scelta da cui non si torna indietro facilmente").
- Functional map: "A one-way door goes to the Human Manager"; "Do · the Human Manager decides"; "Decides: Do, acceptance, level";
  "Moving up takes a Do by the Product Owner and evidence" (and the Italian equivalents).

### Unchanged on purpose

- The historical specification 0.3 and its download (it is the text of that version, apart from the number of the current Guide in its
  notice); the older entries of the Versions page, except the sentence above; "Silence never approves" and "When in doubt, treat it as a
  one-way door" (Guide §5); "Reserved matters stay with you" in the example of "How to use it" and, in the map, "reserved matters (E1)
  always go to the Human Manager" (both true with rc.10); the other diagrams of the historical map, the approval pyramid included (the page is marked as a historical 0.2 diagram); the home page strings of `HOME4` in `generator/content.py` that no page
  renders, the quiz included (`build.py` uses only `invite_btn` of `HOME4`).

## [0.16.0] - 2026-12-18

Scope: Change Requests CR-057 (triage of the review findings by the AI Manager), CR-058 (dependency map and completeness and consistency check) and CR-059 (thirteen lessons, L1 to L13) of the method project, requested by the Human Manager. Site bump: MINOR (content: texts and Versions page news). Kit bumped to 0.15.0 (MINOR, VERSIONING §2.4): it bundles the Guide 1.0.0-rc.9 (+it.1) and the registry 0.16.0, which carry new obligations and new tool behaviour; sha256 `17753156…`. Pinned inputs changed: `guide.ref` is the commit of eiraman/guide 1.0.0-rc.9 (`784bede`, was 1.0.0-rc.8 `76a60ae`) and `profiles.ref` is the commit of eiraman/role-profiles 0.16.0 (`23b676c`, was 0.15.0 `eb92460`). No benefit is claimed: the rules are a trial.

### Changed (CR-057, CR-058, CR-059)

- `guide.ref`: commit `784bede` (full SHA `784bedea3b4024e5cd9be54854db51c8d7c7b396`), Guide 1.0.0-rc.9 (+it.1), the published commit of eiraman/guide; `profiles.ref`: commit `23b676c` (full SHA `23b676c906d17331bb8e29e9c31f198805ae62e9`), registry 0.16.0, the published commit of eiraman/role-profiles (the kit content changes through both pins: details in `kit/CHANGELOG.md`, `controllore/CHANGELOG.md` and `role-profiles/CHANGELOG.md` inside the kit).
- `generator/build.py`: `SITE_VERSION` 0.16.0 and `KIT_VERSION` 0.15.0; the date written in `manifest.json` and shown on the home page is `RC9_DATE`; the comment on `valida_wire.py` cites registry 0.16.0 (the script is unchanged, 0.7.0). The generator code and the start prompt of `LEGGIMI.md` are unchanged: the kit takes the new content from the two pins (no file is added or removed in the registry, so the kit has the same list of files).
- `generator/releases.py`: `LATEST_GUIDE` 1.0.0-rc.9; new constant `RC9_DATE` (2026-12-18, the planned date of the publication); `RC8_DATE` stays as the date of the rc.8 release; new row "rc.9" of the artefact versions, with a new line "Profile template" (IT "Modello dei profili", 0.4.0) in both languages: Guide 1.0.0-rc.9 (+it.1), registry 0.16.0, AI Coordinator 0.25.0, AI Manager 0.9.0, Wire 0.7.0, profile template 0.4.0, `passo.py` 0.11.0, site 0.16.0, kit 0.15.0 (AI Scrum Master 0.5.0, Digital Seniority map 0.5.2, tools 0.6.2, `registra_agente.py` 0.6.0, `valida_wire.py` 0.7.0 and framework 0.4.0 unchanged); the source comment of the AI Manager and Wire cards cites profile 0.9.0, Wire 0.7.0 and registry 0.16.0.
- Versions page (`versioni.html`, `en/versions.html`), intro of rc.8: the sentence that said it was the current release candidate is removed (see Removed); the rest is unchanged.
- Page "Who decides, who executes, who answers" (`ruoli.html`, `en/roles.html`): the AI Manager tile adds "sorts the review findings" (IT "smista i rilievi di revisione"); new rule D: where one role produces and another reviews, a third decides, normally the AI Manager, and the reviewer gives findings and does not close or reject (source: the Role Profile of the AI Manager 0.9.0 and the AI Coordinator profile 0.25.0 of the registry 0.16.0, L1; it is a rule of the registry, not of the Guide).
- Page "How does AI check itself?" (`qualita.html`, `en/quality.html`): tile "Closure on evidence" (IT "Chiusura su prova"): it closes if the mandatory checks pass, and only the AI Manager may close with a deferred or ignored finding, by recording it (it said "only if the mandatory checks pass"; see Removed); rule C adds that the maximum of correction rounds is the last safeguard and that the check of the three conditions (whoever decides sees the history, the register says what happened, the stop works and has been tried) comes first (L9; Guide §9, Work Package record); new rules F (classes of severity, grounded finding, four choices, record with law and reason, a new round only for the findings to be executed, list of the deferred findings in the Manager View), G (what stays with the Human Manager, the exception to the closing rule, with its limits: the rules of §14 cannot be waived this way in the blocking mode (Guide §9, Definition of done), and a blocking finding is deferred or ignored only after it is reclassified (AI Manager profile 0.9.0 and `passo.py` 0.11.0 of the registry; the Guide does not state this second limit)) and D (dependency map, list of impacts, completeness check, reviewer's check). Every sentence follows Guide rc.9 §4, §6 and §9 and the registry 0.16.0.
- Page "What do you read, and what not?" (`documenti.html`, `en/documents.html`): the operational level of the pyramid also lists the dependency map.
- Page "From first idea to service" (`fasi.html`, `en/phases.html`): new rule M, Design produces the dependency map and construction updates it with the code, in the same candidate (Guide §8 and §9).
- Page "How AI Squads are organised" (`squadre.html`, `en/teams.html`), rule 4: the AI Coordinator hands the AI Manager one report per candidate, with the findings in three classes and the outcome of the completeness check.
- Method page, introduction of the block on the AI Manager and Wire: "Two novelties introduced with version 1.0.0-rc.7 and updated in rc.9" (IT "Due novità introdotte con la versione 1.0.0-rc.7 e aggiornate nella rc.9"), instead of "Two novelties of version 1.0.0-rc.7".
- Page "How to use it" (`come-usarlo.html`, `en/how-to-use.html`), "Project documents" item: it also lists the deferred findings, if there are any.
- Page "Frameworks rethought" (`framework.html`, `en/frameworks.html`), "Project memory" item: one sentence on the shared sheet of the project (what the product is, who it is for, what things are called, what it is not), which the roles that work within the context of the project receive and the independent roles do not (L12).
- Role Profile pages (`role-profile.html`, `en/role-profiles.html`): "Role instructions" item adds the expected result for whoever produces an artefact or reviews (profile template 0.4.0, L2); "Qualification" item adds that a change to a profile is tried first on written cases, with the old and the new profile compared (L10). The profile texts change inside the kit, through the registry pin.
- Method page (`metodo.html`, `en/method.html`), AI Manager card: it adds that for each finding of an independent review the AI Manager chooses among four ways and records the choice with law and reason, and that it does not defer or ignore a finding that changes what was asked, the cap or the security (CR-057).
- Method page, Eiraman Wire card: a non-conforming message is no longer "rejected": it is not delivered as a message, its content is kept and only the form is redone, once (Guide §12, Wire 0.7.0 rule 8, L7).

### Added (CR-057, CR-058, CR-059)

- Versions page (`versioni.html`, `en/versions.html`): new release "1.0.0-rc.9" (18 December 2026) with the table of the versions of the components and three news items, in both languages: "The AI Manager sorts the review findings" (it also states that the exception to the closing rule, with its two limits, is a weaker rule, introduced by decision of the Human Manager; the introduction of the release says that the rules come from requests of the Human Manager and from a month of work on a real pilot project, and that the written rules have not yet been exercised on a real project), "The dependency map and the completeness check" and "Thirteen lessons from experience" (L1 to L13 in short; it says that the existing profiles do not have the section "Risultato atteso" yet). It says that the rules are a trial, that no measured benefit is claimed, that only one lesson touches a tool and that the new behaviour of the tools was tried on a scratch project only (as the registry changelog declares).
- Kit content through the two pins: see `kit/CHANGELOG.md`.
- `kit/CHANGELOG.md`: entry [0.15.0].

### Removed

- Versions page, intro of rc.8 (IT and EN): the sentence "It is the current release candidate of the Guide" ("È la release candidate corrente della Guida"), no longer true.
- Page "How does AI check itself?", tile "Closure on evidence" (IT and EN): "It closes only if the mandatory checks pass" ("Si chiude solo se i controlli obbligatori passano"), replaced by the sentence in Changed, because Guide rc.9 §9 allows the exception.
- Eiraman Wire card (IT and EN): "A non-conforming message is rejected" ("Un messaggio non conforme viene respinto"), replaced by the sentence in Changed (Wire 0.7.0 rule 8).
- Nothing else is removed.

### Unchanged on purpose

- The start prompt of "How to use it", except the SHA-256 value of the kit, which the generator writes in the prompt (the page itself changes only in the "Project documents" item above); the evidence pages and the figures on the pilot project (a record of a past run); the rc.8 and earlier entries of the Versions page, except the sentence above; the Scrum text on the AI Scrum Master; the Digital Seniority map.
- Not verified here: the claims of the pages follow the texts of the Guide rc.9 and of the registry 0.16.0 as they are at the two pinned commits; none of the new rules has been tried on a real project.

## [0.15.0] - 2026-12-06

Scope: Change Requests CR-053 (reading map per role), CR-054 (time and rework) and CR-055 (working memory of the governance sessions; no restart for a long context) of the method project, requested by the Human Manager. Site bump: MINOR (content: texts and Versions page news). Kit bumped to 0.14.0 (MINOR, VERSIONING §2.4): it embeds the registry 0.15.0, with new tools (`tools/lettura.py` 0.1.0, `tools/memoria.py` 0.1.0), new behaviour of `passo.py` 0.10.0, `registra_agente.py` 0.6.0 and `fine_turno.py` 0.5.0, and the updated `.claude/settings.json` (new hooks `SubagentStop`, `PreCompact` and `SessionStart`); sha256 `9b153c84…`. The Guide is unchanged (1.0.0-rc.8, `guide.ref` unchanged). Pinned inputs changed: `profiles.ref` is the commit of eiraman/role-profiles 0.15.0 (`eb92460`, was 0.14.0 `24b103a`). No benefit is claimed: the rules are a trial. CR-055 was tested with simulated environment events only; it has not been proved on a real summary of a session.

### Changed (CR-053, CR-054, CR-055)

- `profiles.ref`: commit `eb92460`, registry 0.15.0 (the kit content changes through it: field `lettura` in every profile, AI Coordinator 0.24.0, AI Manager 0.8.0, AI Scrum Master 0.5.0, Wire 0.6.1; details in `controllore/CHANGELOG.md` and `role-profiles/CHANGELOG.md` inside the kit).
- `generator/build.py`: `SITE_VERSION` 0.15.0 and `KIT_VERSION` 0.14.0; the comment on `valida_wire.py` cites registry 0.15.0 (the script is unchanged, 0.7.0). The generator code and the start prompt of `LEGGIMI.md` are unchanged: `build_kit` copies every `.py` of `controllore/tools/` and `controllore/claude-settings.json`, so the two new tools and the new settings arrive without a code change. `controllore/lettura.json` (the reading map of the AI Coordinator over its own documents, used by the registry CI) is not copied into the kit: `AVVIO.md` does not list it and no tool of the kit reads it.
- `generator/releases.py`: in the "rc.8" row of the artefact versions, registry 0.15.0, AI Coordinator 0.24.0, AI Manager 0.8.0, AI Scrum Master 0.5.0, Wire 0.6.1, `passo.py` 0.10.0, `registra_agente.py` 0.6.0, site 0.15.0, kit 0.14.0 (updated in place on 6 December 2026; `RC8_DATE` unchanged; Digital Seniority map 0.5.2, `valida_wire.py` 0.7.0, tools 0.6.2 and framework 0.4.0 unchanged); the source comment of the AI Manager card cites profile 0.8.0, Wire 0.6.1 and registry 0.15.0 (the card text is unchanged and still holds).
- Role Profiles pages (`role-profile.html`, `en/role-profiles.html`), "Technical sheet" item of "What a Role Profile is made of" (IT "Scheda tecnica"): it now also names the reading map (what the role reads at once, what only in a given situation, what never), in both languages.
- Page "Frameworks rethought" (`framework.html`, `en/frameworks.html`), "Project memory" item (IT "Memoria del progetto"): one sentence added. The two governance sessions, AI Manager and AI Coordinator, keep a short working-memory file that the kit is designed to give back after the environment summarises a long session, so that the session can continue with no restart. The sentence says that this was tested with simulated events only, not on a real summary. The statement that every package starts with a new agent is unchanged.
- Role Profile pages: apart from the "Technical sheet" item above, they do not change. The profile texts (reading map in every `profilo.json`; AI Manager cases about a long context) change inside the kit, through the registry pin.

### Added (CR-053, CR-054, CR-055)

- Versions page (`versioni.html`, `en/versions.html`), news of rc.8: one item, "Mappe di lettura, lavoro in parallelo e memoria di lavoro" ("Reading maps, parallel work and working memory"), in both languages. It states the reading map, the start together of ready Work Packages with declared and disjoint files, the start together of the verifications of a candidate with one correction round, the class of the defect in a rejection and the change of approach at the second rejection on the same class, the working memory, and that a restart stays only for a lost or broken session. It says that the working memory was tested with simulated events only, that the rules are a trial and that no measured benefit is claimed.
- Kit content through the registry (`tools/lettura.py`, `tools/memoria.py`, `.claude/settings.json` with the hooks above): see `kit/CHANGELOG.md`.
- `kit/CHANGELOG.md`: entry [0.14.0].

### Unchanged on purpose

- The page "How to use it" and the start prompt (the folder example is illustrative), except the SHA-256 value of the kit, which the generator writes in the prompt, the AI Manager card on the method page, the Eiraman Wire card, the construction-and-review item of the Versions page (the correction rounds set by the mandate and the cause of a rejection given to the builder still hold), and the Scrum and AI Squad texts (one team per Work Package still holds).

## [0.14.0] - 2026-12-06

Scope: Change Request CR-052 of the method project (executive Manager View: at most four items in evidence, a summary of at most 300 words, the complete list on a history page; requested by the Human Manager). Site bump: MINOR (content: texts and Versions page news). Kit bumped to 0.13.0 (MINOR, VERSIONING §2.4): it embeds the registry 0.14.0, with the AI Coordinator profile 0.23.0 (`vista_manager.py` 0.5.0) and the AI Manager profile 0.7.0; sha256 `4705223f…`. The Guide is unchanged (1.0.0-rc.8, `guide.ref` unchanged). Pinned inputs changed: `profiles.ref` is the commit of eiraman/role-profiles 0.14.0 (`24b103a`, was 0.13.0 `c8b6f2e`).

### Changed (CR-052)

- `profiles.ref`: commit `24b103a`, registry 0.14.0 (the kit content changes through it: executive form of the Manager View, `vista_manager.py` 0.5.0 that refuses a View out of form and lays out `storico.html`, history file `eiraman/vista/storico.md`; details in `controllore/CHANGELOG.md` and `role-profiles/CHANGELOG.md` inside the kit).
- `generator/build.py`: `SITE_VERSION` 0.14.0 and `KIT_VERSION` 0.13.0; the comment on `valida_wire.py` cites registry 0.14.0 (the script is unchanged, 0.7.0). The generator code and the start prompt of `LEGGIMI.md` are unchanged.
- `generator/releases.py`: in the "rc.8" row of the artefact versions, registry 0.14.0, AI Coordinator 0.23.0, AI Manager 0.7.0, site 0.14.0, kit 0.13.0 (updated in place on 6 December 2026, CR-052; `RC8_DATE` unchanged); the source comment of the AI Manager card cites profile 0.7.0 and registry 0.14.0.
- Page "How to use it" (`come-usarlo.html`, `en/how-to-use.html`), "What you see in the Manager View": the first two items ("Bad news first", "Decisions for you") become "In evidence" (one to four items ranked by value) and "The rest in brief, and the history" (summary of at most 300 words; the full list on the history page). The "Project tree", "Project documents" and "Architectural view" items are unchanged. In the same page the minimum content of the view reads "bad news in evidence" instead of "bad news first/at the top", and the "Govern from the View" step says that the top of the View holds one to four items and that the history page holds the full list.
- Method page (`metodo.html`, `en/method.html`), AI Manager card: the AI Manager reports its initiatives "in the history page linked from the Manager View" (was: "in the Manager View"), in both languages.
- Role Profile pages (`role-profile.html`, `en/role-profiles.html`): they change through the registry pin only (the AI Manager summary now states the executive form and the history page); no generator text changed.
- Page "How to use it", block "You decide the shape of the view" (IT "La forma della vista la decidi tu"), now "The shape of the View in the kit" (IT "La forma della Vista nel kit"): the text said the Human Manager could have sections of the View added or removed, which the tool 0.5.0 refuses; it now says that the View has a fixed shape in the kit, that a different shape is a project decision that requires changing the tool, and that the project documents can be added, removed or rearranged by the AI Coordinator (they are listed from `documenti` in the project state, or the default list). The minimum content reads "bad news in evidence or in the summary" and "the spend against the cap" (was "the budget").
- Page "How to use it", "Budget" item: the claim of a warning at 80% and a stop at 100% is removed, because no profile or tool of the registry 0.14.0 carries it; it now says that the spend against the cap is always stated (in the progress item or in the first line of the summary), that the tree shows the spend of each task when it is measured, and that what is not measured stays "unknown".
- Page "How to use it", Italian mock of "Govern from the View": "In alto, in evidenza, trovi…" is now "In evidenza trovi…" (English unchanged).

### Added (CR-052)

- Versions page (`versioni.html`, `en/versions.html`), news of rc.8: one item, "The Manager View becomes executive" ("La Vista del Manager diventa executive"), in both languages. No measured benefit is claimed.
- `kit/CHANGELOG.md`: entry [0.13.0].

## [0.13.1] - 2026-12-06

Scope: Change Request CR-050 of the method project (owner's request on the site text: the "Why it exists" paragraph says nothing
concrete, grammar and syntax of the Italian text, name of the levels). Site bump: PATCH, wording and labels only; no rule and no
meaning changes. Kit unchanged (0.12.0, sha256 `19ff557e…`). Pinned inputs unchanged.

### Changed (CR-050)

- Method page, "Why it exists" (`metodo.html`, `en/method.html`): the paragraph is rewritten in concrete terms (who decides, when work is
  finished, what it costs; the data and risks of a small application built by oneself; classification before building; Security Report
  for personal use; in an organisation a project above the qualified adoption level normally stops, unless the Human Manager decides
  otherwise in the cases the Guide allows). The twin sentence on the home page ends in
  the same terms ("Eiraman makes these risks visible: it classifies the project before building and ... reports them in the Security Report").
- Rename: the levels of Guide §14 are called "Adoption levels" (Italian "Livelli di adozione", the Guide's own name) in the navigation, the
  card, the page title, headings, pager and breadcrumb, the method overview and the "Scope and risk management" cards; this replaces
  "Levels" and "Applicability levels". File names, URLs, dictionary keys and anchors are unchanged. Digital Seniority levels,
  documentation levels, test levels and "risk level" keep their names.
- Italian grammar and syntax proofreading after an independent review: 32 Italian sentences changed (agreement and pronouns, a calque,
  subjects made explicit, over-long chained sentences split, ambiguous wording clarified, "modo" to "modalità"), and 18 English
  sentences changed where they had the same defect. The label "Hands, Foot, Eyes, Ears" is now "Hands, Feet, Eyes, Ears" on both
  language pages (the Italian description already said "piedi"). No rule changes. The kit README text in `generator/build.py` is
  deliberately unchanged, so the kit stays byte-identical.
- `SITE_VERSION` 0.13.1 in `generator/build.py`; the versions page lists site 0.13.1.

## [0.13.0] - 2026-12-05

Scope: Change Request CR-047 of the method project (twelve rules from a real project: handover abstracts that reach the agents
that continue, lessons register, review criteria before construction, regression set and correction rounds, test isolation, object
of a review order, staffing check, when the AI Manager writes) and CR-048 (copy-edit of the site text, Italian and English). The
site and the kit present The Eiraman Guide 1.0.0-rc.8 (+it.1) and the Role Profiles registry 0.13.0. Site bump: MINOR, changed
and added texts (VERSIONING §2.4). Kit: 0.12.0 (see [kit/CHANGELOG.md](kit/CHANGELOG.md)). This entry folds the candidate
0.12.2, which was never released (CR-048, proofreading only, kept below as it was written): the next released number is
0.13.0. Pinned inputs: Guide `76a60ae…` (1.0.0-rc.8, translation 1.0.0-rc.8+it.1) and registry `c8b6f2e…` (role-profiles 0.13.0).
The pins are the commits of `eiraman/guide` and `eiraman/role-profiles` published with this release (publication order: guide,
role-profiles, site). Date 2026-12-05 is the planned one (`RC8_DATE`, also the manifest `date`): the publisher corrects it if the
Do falls on another day.

### Changed (CR-047)

- `guide.ref` is the Guide rc.8 commit `76a60ae…` and `profiles.ref` is the registry 0.13.0 commit `c8b6f2e…`. The kit built with
  these pins carries the AI Coordinator profile 0.22.0 (`passo.py` 0.9.0, `registra_agente.py` 0.5.0, `valida_wire.py` 0.7.0),
  `governo/manager-ai` 0.6.0, `_dialetto` (Wire) 0.6.0 and `analisi-funzionale/scrum-master-ai` 0.4.2.
- `SITE_VERSION` 0.13.0 and `KIT_VERSION` 0.12.0; `RC7_DATE` becomes `RC8_DATE` (2026-12-05) in `generator/releases.py`, `content.py`
  and `build.py`; `LATEST_GUIDE` 1.0.0-rc.8. The home note and the manifest `date` follow.
- Versions page (`versioni.html`, `en/versions.html`): new entry rc.8 (seven items of news and the versions of the artefacts:
  Guide, registry, AI Coordinator, AI Manager, AI Scrum Master, Seniority map, Wire, tools, the three scripts `passo.py`,
  `registra_agente.py`, `valida_wire.py`, framework, site, kit). The rc.7 entry no longer says it is the current release
  candidate and carries its own date, no longer the constant of the latest release. The row "Tools" 0.6.2 is the tools repository,
  unchanged (published tag v0.6.2, `TOOLS_REF` of the registry); the framework row 0.4.0 is the published tag v0.4.0, also unchanged by this release.
- Texts of the method, in Italian and English, short additions that keep the site consistent with rc.8:
  Phases page, rules H (handover abstract and dependencies), L (lessons register) and D (staffing check at the close of Design);
  Quality page, rules C (review criteria before construction, permanent checks, correction rounds) and T (test isolation);
  Decisions page, rule E7 (a use judgment of the Human Manager starts with a short trial); Rhythm page, rule M (when the AI Manager
  writes to the Human Manager); Frameworks page, a seventh difference between people and machines (project memory);
  Method page, the AI Manager card (when it writes) and the Eiraman Wire card (the handover abstract has fixed fields). After the
  independent review the sentences follow the Guide rc.8 wording: the handover abstract closes every Work Package and Discovery,
  proof of concept and Design (not "every phase"); "build di prova" / "trial build"; "when an acceptance criterion is your own
  judgment of use"; "outside the Manager View" for when the AI Manager writes; the AI Manager and Wire cards say "Two novelties of
  version 1.0.0-rc.7" (they describe rc.7, not rc.8).

### Fixed (review of 0.13.0)

- `README.md`, "Known open items": the stale bullet saying that the pinned Guide commit is `2635a69` (rc.5) and that `guida.html` is a placeholder is removed.
- Frameworks and Quality pages: the link to the Extended Framework `VALUES.md` used the anchor `attempts-before-promotion`, broken since framework 0.4.0, where the heading is "Promotion"; the anchor is now `promotion` (labels "Promozione" / "Promotion").
- `generator/build.py`: the comment on `valida_wire.py` no longer calls it a copy of the tools repository file; it says the registry's own copy is 0.7.0 in registry 0.13.0, while the tools repository is at 0.6.2.

### Fixed (CR-048, formerly candidate 0.12.2)

- English text: the Italian word in "Manager umano gates" (Frameworks page, Design Thinking) is now "Human Manager gates".
- English text: the unbalanced sentence "it brings to the person spending above the cap, changes of what was asked…" (Versions
  page) now reads "it brings to the person any spending above the cap, any change of what was asked…", as the Italian does.
- Role Profiles page, content fix (leftover of CR-033, which moved the AI Coordinator card to SD1): the card still said "livello alto" /
  "senior tier" next to Seniority SD1, contradicting its own text ("lavora alla base (SD1)"); it now says "livello base" / "base tier".
- Italian and English texts that did not match: the "What's new about it" button (EN "Pilot data", IT "I progetti sviluppati con il
  metodo") is now "Projects developed with the method" in English; the home flow and the "Come usarlo" guide say "AI Design Thinking" in
  both languages (the Italian had "Design Thinking AI"); the Versions news "Una piramide di competenza digitale" now names the
  Digital Seniority like the English title does.
- Consistent terms: "AI coordinator" → "AI Coordinator"; "work package" → "Work Package" (AI Squads page); "Manager view" and
  "Manager's View" → "Manager View" (English, all pages, start-up prompt included); "unit cost" and "costo unitario" → "Unit Cost" (Frameworks page).
- Spelling and punctuation: "a se stesso" → "a sé stesso" (Versions page); English quotation marks “…” instead of «…» and "…" in the
  Versions, Method and Author pages.

### Removed (CR-048; repetitions, each one is still said on the same page)

- Method page: the sentence on the ownership of Scrum, Design Thinking and TOGAF® was printed twice (under the practices table and
  in the closing note); it stays under the table.
- Principles page: "Every rule of the method derives from one of these principles" repeated the page claim; the introduction keeps
  only the rule on practices that contradict a principle.
- Levels page: the sentence "the more people use the result, the more safeguards are required" repeated the page claim directly
  below the title; it stays in the claim.
- Phases page: the story of "The Pearl of Love" repeated "changing the Vision means opening a new project", which is rule V of the
  same page; it stays in the rule.

## [0.12.1] - 2026-11-28

Scope: Change Request CR-042 of the method project. PATCH (VERSIONING §2.4): a text removed at the request of the Human
Manager, no new content. Kit 0.11.0, Guide `599c44f…` and registry `ba1b92e…` unchanged.

### Removed

- The box "Che cosa non è dimostrato" / "What is not demonstrated" on the Versions page (`versioni.html`, `en/versions.html`),
  in the entries rc.7 and rc.6. The statement that the release candidate is not measured stays in the introduction of the
  entries rc.7 and rc.6. The generator no longer carries the `honest` data and the code that drew the box.

## [0.12.0] - 2026-11-28

Scope: Change Request CR-041 of the method project (and CR-033 to CR-040 that it carries): the site and the kit present
The Eiraman Guide 1.0.0-rc.7 (+it.1) and the Role Profiles registry 0.12.0. Site bump: MINOR, new page and changed texts
(VERSIONING §2.4). Kit: 0.11.0 (see [kit/CHANGELOG.md](kit/CHANGELOG.md)). Pinned inputs: Guide `599c44f…`
(1.0.0-rc.7, translation 1.0.0-rc.7+it.1) and registry `ba1b92e…` (role-profiles 0.12.0). Release date 2026-11-28 is the
planned one (`RC7_DATE`, also the manifest `date`): the publisher corrects it if the Do falls on another day.

### Kit 0.11.0

- Kit (CR-035): `build_kit` rewrites the `LEGGIMI.md` start prompt and the «Stato» paragraph for the AI Manager (`governo/manager-ai`, `tools/passo.py --sessione-manager`, `tools/permessi.py`); see `kit/CHANGELOG.md`. The site pages that name the Interpreter (`content.py`) wait for the Guide RFC 0008.
- Kit (CR-033): `build_kit` adds `tools/registra_agente.py` and `.claude/settings.json` from `controllore/` when the registry has them: the environment check before every agent start.
- Kit (CR-033, review of the profiles): `build_kit` ships every tool of `controllore/tools/` in `tools/`: `passo.py` (next step and `--ordine`), `fine_turno.py` (end-of-turn hook), `controlla_citazioni.py` and `conta_messaggio.py` (Interpreter checks), `valida_wire.py` (copy of the tools repository, kept in the registry because the site does not read that repository), besides `vista_manager.py` and `registra_agente.py` (now also a PostToolUse hook). `.claude/settings.json` now carries the PostToolUse and Stop hooks and the `permissions.deny` list; it also adds `schede/*.md`, `RIFERIMENTO.md` and `QUALIFICAZIONE.md` in the kit root, next to `CONTROLLORE.md`, when the registry has them. The kit `LEGGIMI.md` asks to keep real data outside the project folder and states what the environment blocks and what it does not; its start message is now the Interpreter's (two sessions, as in `AVVIO.md`), not a single-session message for the AI Coordinator.

### Added (CR-041, WP-41C)

- Versions page (`versioni.html`, `en/versions.html`), in the footer: the releases of the method, newest first, with the
  date, the main news in plain language, what is not demonstrated (the Guide is "not measured"; the first informal
  comparison with the simple baseline is stated neutrally and short; the Discovery and Design changes are not yet tried in a
  real pilot) and the versions of the artefacts of each release. Generated from one data file, `generator/releases.py`,
  which also holds the single constant of the release date (`RC7_DATE`, planned date `2026-11-28`) and the
  artefact versions of rc.7 (registry 0.12.0, Coordinator 0.21.6, AI Manager 0.5.3, Seniority map 0.5.2, Wire 0.5.2, tools 0.6.2,
  framework 0.4.0, kit 0.11.0, site 0.12.0). The artefacts and the release carry no "candidate" state, as rc.6 did in 0.11.0: rc.7 is the current release candidate of the Guide, not measured (the intro of the rc.7 entry says so).
- Home page: a note with the latest version and its date, driven by the same constants, linking the Versions page.
- Method page: a section on the AI Manager and on Eiraman Wire (what each is, why in terms of management practice, what it
  does and does not do), written vendor-neutral and without measured benefits.

### Changed (CR-041, WP-41C)

- The Interpreter is replaced by the AI Manager in the Roles tile, the AI Squads pyramid and the Role Profiles page (SD4 row and
  Coordinator card): the Interpreter was superseded before any release. The pinned Guide (rc.7) names the AI Manager.
- `SITE_VERSION` 0.12.0 and `KIT_VERSION` 0.11.0 (the kit start prompt and tools changed, CR-035).
- `guide.ref` is the Guide rc.7 commit `599c44f…` and `profiles.ref` is the registry 0.12.0 commit `ba1b92e…`
  (WP-41E, integration of rc.7). The kit built with these pins carries `governo/manager-ai` and the registry 0.12.0,
  with the AI Coordinator profile 0.21.6.
- Role Profiles page: the superseded profile `governo/interprete` (`stato: sostituito`) is no longer listed among the active profiles (`_rp_load`), so the count goes from 52 to 51; the SD4 row says Opus with high reasoning, as the registry and D-041-C.
- `manifest.json`: `date` is `RC7_DATE` (it was a literal 2026-11-27, the date of 0.11.0).

### Changed

- Role Profiles page (IT and EN): the Digital Seniority text and table are restated by role (SD1 base and
  Coordinator; SD2 planning and design; SD3 Discovery roles that interpret needs; SD4 the AI Manager and Do records;
  SD5 only after a Do with a budget). The fallback to SD3/SD4 for tasks outside the catalogue is removed: such a task
  runs at the level of its role. Level rises are rare and follow the recorded cause. The AI Coordinator card now
  works at the base (SD1) and the AI Manager is the only role in contact with the Manager.
- AI Squads page: the three-tier pyramid is rewritten (AI Manager and Discovery roles; planning and design; the base),
  with the cost of review counted apart, and a tile on the agent dialect is added.
- Roles page: new tile for the AI Manager.
- Principles and Quality pages: whoever checks works one level above; the oracle runs first, then review by samples on
  a different model, always complete for the risk class (new rule R in Quality).
- Frameworks page: two new differences between people and machines (agents' time; communication between agents); the
  checker line and the DevSecOps text mention the reviewer one level above.
- Generator: the Coordinator card shows SD1 instead of SD4.

## [0.11.0] - 2026-11-27

Scope: Change Requests CR-029, CR-030 and CR-031 of the method project, decisions D-IT-1 and D-031 of the Human
Manager: the site and the kit present The Eiraman Guide 1.0.0-rc.6 (+it.1) as the reference of the method (English
canonical, curated Italian translation valid), and the Italian specification 0.3 only as a historical,
non-normative text superseded by the Guide. The text of CR-015 (data and risks of the small applications that people
build for themselves), prepared before and never published, is recovered and aligned to the Guide. Site bump:
MINOR: new pages and changed texts (VERSIONING §2.4). Kit: 0.10.0 (see [kit/CHANGELOG.md](kit/CHANGELOG.md)).
Pinned inputs: Guide `4184518…` (1.0.0-rc.6, translation 1.0.0-rc.6+it.1) and registry `717ab65…` (role-profiles
0.11.0, AI Coordinator profile 0.13.0). **Before the release both pins must be the published commits** of
`eiraman/guide` and `eiraman/role-profiles` (publication order: guide, role-profiles, site); the links to
`guidance/VALUES.md` and `guidance/BENCH.md` of `eiraman/framework` work once the Extended Framework 0.3.0 that
contains them is published. This version was prepared in two candidates (rc.5 with registry 0.8.0, then this one); only
this one is released.

### Added

- `guide.ref`: the full commit SHA of the `guide` repository read by the build (`4184518…`, Guide 1.0.0-rc.6),
  same pattern as `profiles.ref`. `generator/build.py` refuses a guide checkout (`EIRAMAN_GUIDE`, default
  `../guide`) that is not the root of a git repository at that commit with a clean tree, with the same message
  and override as the registry (`EIRAMAN_GUIDE_UNPINNED=1`, the manifest says `publishable: false`); the check is
  now one function for both inputs. `EIRAMAN_GUIDE_IT` points to another Italian translation (development only:
  outside the checkout the build is not publishable).
- `.github/workflows/site-build.yml`: reads `guide.ref` and checks out `eiraman/guide` at that commit.
- Pages `en/guide.html` and `guida.html`: The Eiraman Guide rendered from the guide repository, with the version
  label "1.0.0-rc.6 · release candidate · not measured" ("non misurata" in Italian: the third part is the Status line
  of the Guide, read by the build, not a statement of the site), a table of contents and the Markdown download (`guide/EIRAMAN-GUIDE.md`,
  `guide/EIRAMAN-GUIDE.it.md`). The Italian page says that the English text is canonical and links it. The build checks that the translation
  declares the version of the English text and its own version (`1.0.0-rc.6+it.1`). When the translation is absent the build renders a placeholder, reports `guide-it` under `placeholders` and the Italian
  pages link the English Guide.
- Sub-sections of the Guide get stable anchors by number (`s8-1`, `s14-2`), the same in every language;
  `<https://…>` links are rendered.
- Component pages: a block "Nella Guida" / "In the Guide" with links to the sections of the Guide that carry the
  rules of the page (`GUIDE_REF` in `generator/content.py`), a note that the Guide states no values, and, when the
  build has the specification, a secondary link to the historical text. The build checks that every Guide section
  the site links to exists in the English text and in the translation.
- `manifest.json`: `guide_commit`, `guide_version`, `kit.bundled.guide_it`.

### Changed

- `specifica.html`, `en/specification.html`: titled "Specifica 0.3 (storica)" / "Specification 0.3
  (historical)", with a notice that the text is historical, non-normative and superseded by the Guide, linking the
  Guide pages; the claims of "normative text" are removed. The text and its Markdown downloads are unchanged and
  keep their addresses.
- Navigation: "La Guida" / "The Guide" replaces "Specifica" in the header; the footer lists the Guide and the
  historical specification. The method page, the last component page (next page) and the page of the Framework
  (rule links "Guida §N", `FW_GUIDE`) point to the Guide; the functional map points to the Guide for the codes
  E1-E6 and K1-K9. The project description of Eiraman names the Guide, not the specification.
- The start prompt on "Come si usa" / "How to use" and the steps of the guided path read `guide/EIRAMAN-GUIDE.md`
  ("the Guide is the reference of the method"); the sentence on the specification 0.3 is gone, because the AI
  Coordinator profile 0.13.0 reads the Guide itself. The SHA-256 of the kit in the prompt follows the new kit.
- Leftovers: "Eiraman 0.3" and "specifica 0.2" in the generator, its docstring and the cards of the method page.
- `README.md`: inputs, `guide.ref`, `EIRAMAN_GUIDE`, the manifest fields; the wrong statement that the
  specification is not imported is replaced by what the build does.
- `manifest.json`: `version` 0.11.0, `kit.version` 0.10.0; `kit.bundled`: `guide` 1.0.0-rc.6, `guide_it` 1.0.0-rc.6+it.1
  (the version of the translation, no longer a flag), `registry` 0.11.0, `ai_coordinator_profile` 0.13.0;
  `registry_commit` `717ab65…`, `guide_commit` `4184518…`.
- Kit 0.10.0 (see [kit/CHANGELOG.md](kit/CHANGELOG.md)): rebuilt from registry 0.11.0 and Guide rc.6 (English and
  Italian); it now contains 62 `CHANGELOG.md` files (60 in the folders of the profiles and of the families, the one of
  the registry and the one of the AI Coordinator, `controllore/CHANGELOG.md`), decision D-VER-2; the `LEGGIMI.md` sentence that told the Coordinator to follow the
  Guide if the profile cited the specification 0.3 is replaced by one neutral line.
- Levels page (`livelli.html`, `en/levels.html`): the texts that said that the method stops at any level now say that it
  does so in the blocking mode and that in the informative mode the case is recorded in the Security Report (Guide §14,
  Classification mode); the same for the "Out" card, the rule "Out" and the sentence "when in doubt, work stops".

### Added by the recovery of CR-015 and the new Guide

- Recovery of CR-015 (branch `cr-015-livelli-perche`, commit `de12f52`, never published), ported to the current code and
  aligned to the Guide rc.6, in Italian and English: in the home «Contesto» a sentence on the small applications that
  anyone can build with AI without knowing what data they handle or what happens if the computer is stolen; in the
  method «Perché esiste» a sentence on whoever builds a small application for themselves; on the Levels page a block
  «Che cosa si sa prima di costruire» / "What is known before building" (`LEVELS[...]["aware"]` in
  `generator/content.py`, rendered by `levels_graphic()` in `generator/build.py`): the Manager's role extends to
  security (Guide §2), the Security Officer classifies the project (§14) with a checklist, two tiles (what data, where
  it will be exposed), an example and a note, and two tiles for the two modes (informative by default when the method
  is used for oneself, blocking in every other case). The old wording "checklist run by an AI agent with compliance
  skills" is replaced by the Security Officer, the classification and the two modes. The old version numbers and
  changelog of CR-015 are not carried.
- Method page: a short block "Il metodo si applica a sé stesso" / "The method applies to itself" (Guide §2 and §15):
  every rule is a hypothesis measured against a baseline, and, because the Guide says so in its Status, that the
  version is a release candidate not measured; links to Guide §15 and to the guidance for the test bench
  (`eiraman/framework`, `guidance/BENCH.md`). The sentence on "not measured" appears only while the Guide's Status
  says it.
- Component pages "ritmo", "decisioni" and "qualita": the note that the Guide states no values now links the
  guidance `guidance/VALUES.md` of the Extended Framework by anchor (`wave-spending-thresholds`,
  `cadence-of-the-governance-cycle`, `deadlines-of-a-do`, `number-of-candidates-k3`, `attempts-before-promotion`);
  `GUIDE_VALUES` is now a map page to anchors and `FW_GUIDANCE_URL` is the base address.
- `generator/build.py`: `page()` has the option `plain` (the page text is not passed through the site glosses, `gloss()`:
  used by the Guide pages, whose text is rendered as it is) and the CSS `.notice` (notice box of the
  historical specification and of the Guide pages) and `.gref` (block "Nella Guida" / "In the Guide" of the component
  pages) in `generator/site-extra.css`; these were part of 0.11.0 and were not named in this entry; `.measure` is new.

### Corrections of the independent review of the first candidate (REV-029-02)

- Framework page, "architettura", second rule: it linked Guide §10, which says nothing on local and external engines.
  It now says what §1 says ("Local and external boundary": only what the mandate authorises leaves the Development
  Environment) and links §1; the claim "chosen by measuring the same load" is dropped, because no rule of the Guide
  carries it.
- Framework page, "scrum", second rule (SWOT on a change of Decision): it links Guide §5 ("Changing a Decision"), no
  longer §7.
- "Come si usa": the kit tree shows `tools/vista_manager.py`, and the zip contains it (`controllore/tools/` of registry
  0.11.0). The tree of the project folder now lists `AVVIO.md`, `controllore/` and
  `guide/EIRAMAN-GUIDE.it.md` too; it is a list of the main entries (`LEGGIMI.md` and `LICENSE.md` are not shown) and
  every entry it shows was compared with the zip for this release.
- The note "i valori indicativi sono nel Framework esteso": see above, it links `guidance/VALUES.md`; the bench
  guidance is linked where the site speaks of the measure of the method.

### Corrections of the independent review of the second candidate

- The links of the note of the Italian translation to files of the guide repository are rewritten when the Guide
  is rendered (`lm()` in `generator/build.py`): the canonical text goes to the site page of the English Guide,
  glossary, source notes and changelog of the translation to the repository (they were four broken links).
- Principles, rule 3: "Esclusioni (modalità bloccante)" / "Exclusions (blocking mode)", with the case recorded in
  the Security Report in the informative mode.
- Levels page and home: the block is titled "Che cosa si sa, e quando" / "What is known, and when", because in the
  informative mode the Security Officer is silent and the knowledge comes with the Security Report; the sentences of
  the home and of the method say so. The class cannot exceed the level of the adopter in the blocking mode only, except
  by the decision of the Human Manager to run a class 1 project at level 0 (Guide §14.2); the automatic descent of level
  is stated for the blocking mode; the mode is one the Human Manager may choose, with the defaults otherwise.
- Italian terms as in the glossary of the translation: baseline, "sé stesso", Change Request (and suggestions),
  checklist, "ruolo AI di compliance con un proprio Role Profile", Indicazioni (Guidance), "fuori perimetro",
  "categorie particolari di dati personali". English: "Normative details" becomes "Requirements in detail".
- Architecture page: rule 5 is now the "Component contract" of Guide §10 (the claim on the TOGAF views and on the
  measure of local and external engines is dropped: the Guide does not state it); the tile "Motore locale o esterno"
  becomes "Confine locale ed esterno" / "Local and external boundary" (Guide §1), and the page links §1 as well as §10.
  TOGAF stays only in the origin of the practice, as the source it comes from.
- Functional map (`mappa.html`, `en/map.html`): a notice that the diagrams are historical (0.2) and that the
  reference is the Guide.

### Removed

- On the component pages, the excerpts of the normative text of the specification 0.3 ("Testo normativo completo")
  and the links "Leggi nella specifica": the Guide is the reference and is linked section by section. The excerpts
  were a copy of the historical text; the whole text stays on the historical specification page.

## [0.10.2] - 2026-11-27

Scope: Change Request CR-026 of the method project: the registry read by the build is declared in one place
and checked, so that a local build cannot read a registry other than the one the CI reads (a publication build
almost shipped an unreleased branch of `role-profiles`). Site bump: PATCH: no served file changes; manifest
metadata and build tooling only (VERSIONING §2.4). The kit does not change and stays 0.9.0. The pinned
registry does not change: `0bc7f86…`, role-profiles 0.8.0.

### Added

- `profiles.ref`: the full commit SHA of `role-profiles` read by the build, with the registry version in a
  comment. It is the single source of truth.
- `generator/build.py`: before building, the checkout in `EIRAMAN_PROFILES` must be a git repository whose
  `HEAD` is the SHA in `profiles.ref`, with no uncommitted changes; otherwise the build exits with an error
  that explains how to get a matching worktree. `EIRAMAN_PROFILES_UNPINNED=1` overrides the check for
  development. The folder must be the root of the git repository, not a subfolder of it (`git rev-parse
  --show-toplevel`, compared with `realpath`). A missing `git` is reported as "not a git repository", and a
  missing `profiles.ref` or a value that is not 40 lowercase hexadecimal characters ends with a clear message;
  these checks also apply with the override.
- `manifest.json`: `registry_commit` (the commit actually read) and `publishable` (`false` when the override
  was used).
- `CHANGELOG.md`: the comparison links of 0.10.1 and 0.10.2; `[Unreleased]` now starts from v0.10.2.
- `README.md`: build instructions with a pinned worktree, the new variable, the new manifest fields.

### Changed

- `.github/workflows/site-build.yml`: `PROFILES_REF` is no longer written in the workflow; a step reads it from
  `site/profiles.ref` before the checkout of `role-profiles`. Same value as before.
- `manifest.json`: `version` 0.10.2, the new fields. The `sha256` fingerprints of the served files are
  unchanged. `kit.version` stays 0.9.0.

## [0.10.1] - 2026-11-27

Scope: Change Request CR-025 of the method project, decision D-VER-2: every versioned artifact inside a
repository has its own changelog, whose first entry points to the repository changelog for the earlier
history. Site bump: PATCH: no served file changes; manifest metadata only (VERSIONING §2.4). The kit does not change and stays 0.9.0.

### Added

- `kit/CHANGELOG.md`: the changelog of the kit, with one entry for each kit version from 0.4.0 to 0.9.0,
  reconstructed from this file, and a first note that the earlier and joint history is in this file. The file
  is a source of the repository: the generator does not put it in `kit/eiraman-kit.zip` and does not serve it.
- `README.md`: a line that names `kit/CHANGELOG.md` as the changelog of the kit and says it is not in the zip.

### Changed

- `manifest.json`: `version` 0.10.1, fingerprints. `kit.version` stays 0.9.0.

## [0.10.0] - 2026-11-27

Scope: Change Request CR-024 of the method project. Site bump: MINOR, a new page (VERSIONING §2.4). The kit
does not change and stays 0.9.0.

### Added

- New page «Le prime evidenze» (`evidenze.html`) and its English version «First evidence»
  (`en/evidence.html`): what Eiraman is, four figures from the project records on the checks made between 24
  and 27 November 2026 while building the method, and three examples. The text is the one set by the Human
  Manager.
- Footer link to the new page on every page with the footer, except the home pages (`index.html`,
  `en/index.html`), which do not change.

### Changed

- All other pages with the footer: the footer link above.
- `sitemap.xml`: the two new pages.
- `manifest.json`: `version` 0.10.0, `date` 2026-11-27, fingerprints.

## [0.9.0] - 2026-11-26

Scope: Change Requests CR-011 and CR-012 of the method project. The kit follows the Role Profiles registry
0.8.0 (commit `0bc7f8624e484b2aacd3731c25a13377bc57a84f`), which contains 0.7.0 and its corrections. A first
candidate of this version followed registry 0.7.0 and was never published. Site bump: MINOR, a bundled
artifact has a MINOR (VERSIONING §2.4). Kit 0.8.1 → 0.9.0: MINOR.

### Changed

- Kit: the registry is 0.8.0 and the AI Coordinator profile is 0.7.0. The AI Coordinator profile fixes the
  order of the steps of a project, requires a recorded phase check before any Work Package that builds the
  product and forbids skipping or reducing a mandatory phase on its own choice; `STATO.md` and
  `tools/vista_manager.py` add the phase of each package and an automatic bad news when build work starts
  with Discovery or Design and planning not closed. The Design Thinking Facilitator profile (0.5.0) and the
  AI Coordinator profile carry the engagement brief of Discovery; the AI Reviewer profile (0.3.0) checks the
  phase check. Details in the registry changelog, entries 0.7.0 and 0.8.0.
- With this kit the AI Coordinator states the applicability gate in full: a project whose class exceeds the
  qualified level of the adopter does not start (Guide §14). An adoption at level 0 cannot start a project of
  class 1 or 2, for example one that keeps data of colleagues; with the kits up to 0.8.1 such projects
  started after a decision of the Human Manager.
- Projects pages (`progetti.html`, `en/projects.html`): 433 catalogued tasks (they said 432).
- Role Profiles pages, read from the registry: the catalogues of the changed profiles.
- The start prompt in `come-usarlo.html` and `en/how-to-use.html` carries the SHA-256 of the new kit.
- `manifest.json`: `version` 0.9.0, `kit.version` 0.9.0, `kit.bundled` gives `registry` 0.8.0 and
  `ai_coordinator_profile` 0.7.0.
- CI: `PROFILES_REF` in `site-build.yml` pins role-profiles 0.8.0.

The known gaps of 0.8.0 stay open: the pages that tell the method still follow specification 0.3, and the
kit does not contain the Guide.

## [0.8.1] - 2026-11-26

Scope: Change Request CR-010 of the method project. The kit follows the Role Profiles registry 0.6.1
(commit `ab294eff14d5b88ef4b40fd63bacead2399e450c`), a PATCH that corrects 0.6.0 after its independent re-review.
Site bump: PATCH, a bundled artifact has a PATCH (VERSIONING §2.4). Kit 0.8.0 → 0.8.1: PATCH.

### Changed

- Kit: the registry is 0.6.1 and the AI Coordinator profile is 0.5.1; the bundled files that change are those
  listed in the registry changelog, entry 0.6.1 (the AI Coordinator profile, `_seniority/SENIORITY.md`, five
  family files, two profiles and the registry changelog).
- The start prompt in `come-usarlo.html` and `en/how-to-use.html` carries the SHA-256 of the new kit.
- `manifest.json`: `version` 0.8.1, `kit.version` 0.8.1, `kit.bundled` gives `registry` 0.6.1 and
  `ai_coordinator_profile` 0.5.1.
- CI: `PROFILES_REF` in `site-build.yml` pins role-profiles 0.6.1.

No page text changes. The known gaps of 0.8.0 stay open.

## [0.8.0] - 2026-11-26

Scope: two Change Requests of the method project released together. CR-007 implements RFC 0002
(`guide/rfcs/0002-governo-family.md`), alternative B (Do-S18). CR-010 (Wave CONS-01) brings the site and the
kit to the Role Profiles registry 0.6.0 (candidate commit `8eb5fa852faeac6ea91219b85beb30b4f512c31b`), which is
aligned to The Eiraman Guide 1.0.0-rc.3. The first candidate of this version (Wave GOV-01) followed registry
0.4.2 with kit 0.7.1 and was never published; this entry replaces it. Site bump: MINOR, content (VERSIONING
§2.4). Kit 0.7.0 → 0.8.0: MINOR, because the bundled registry and the bundled AI Coordinator profile have a
MINOR, marked breaking in the registry changelog.

**Order of publication:** tools 0.3.0, then role-profiles 0.6.0, then this release.

### Changed

- About page (`chi-sono.html`, `en/about.html`), "Family groups" tile ("Gruppi di famiglia"): the list ends
  with "Governance & Assurance", the family group of `governo/` created by RFC 0002, in Italian and English.
  Until this release Do-S16 kept Governo off the list; the description of family groups is unchanged.
- Role Profiles pages (`role-profile.html`, `en/role-profiles.html`), read from the registry: the AI Scrum
  Master is listed in Functional analysis (registry 0.5.0); the Digital Seniority paragraph says that a task
  outside the list runs at the fallback level the mandate sets, indicative value SD3, and SD4 for
  architecture, security and effects hard to undo (it said "runs at SD4"); in the table of levels the word
  "fallback" moves from SD4 to SD3, as an indicative fallback.
- Projects pages (`progetti.html`, `en/projects.html`), the counts of the registry: 48 profiles in 8 families
  and 432 catalogued tasks (they said 47 and 420).
- Manager View description: Work Packages in progress show the mandatory checks passed over the total (it
  said "with their percentage").
- Kit: the registry is 0.6.0 and the AI Coordinator profile is 0.5.0, with `STATO.md` and
  `tools/vista_manager.py` of that release; `role-profiles/governo/FAMIGLIA.md` is 0.2.3;
  `role-profiles/README.md` names Governance & Assurance. The changes of the bundled files are in the
  registry changelog, entries 0.5.0, 0.5.1 and 0.6.0.
- The start prompt in `come-usarlo.html` and `en/how-to-use.html` carries the SHA-256 of the new kit.
- `manifest.json`: `version` 0.8.0, `kit.version` 0.8.0, and `kit.bundled` gives `registry` 0.6.0 and
  `ai_coordinator_profile` 0.5.0. `date` stays 2026-11-26.
- CI: `PROFILES_REF` in `site-build.yml` pins the role-profiles 0.6.0 candidate commit
  (`8eb5fa852faeac6ea91219b85beb30b4f512c31b`, not yet tagged).

No page is added or removed. Compared with the deployed 0.7.0, the served files that change are the two About
pages, the two start-prompt pages, the two Role Profiles pages, the two Projects pages and the kit.

### Known gaps

- The pages that tell the method (how it works, phases, quality, the method map) still follow specification
  0.3. Where the Guide 1.0.0-rc.3 replaced a rule, the page and the kit differ: for example the page says
  that the agent of scripted functional tests "fixes trivial errors itself", that convergence is "by a single
  analyst" and that verification of security and personal data "uses a different model", while the profiles
  in the kit follow the Guide. Bringing those pages to the Guide is a content change of its own.
- The kit ships specification 0.3 as `framework/Eiraman.md` and does not contain the Guide. The AI
  Coordinator profile in the kit says on which rules it prevails over the specification.

## [0.7.0] - 2026-11-26

Scope: Change Requests CR-004, CR-005 and CR-006 of the method project (Wave REL-07). The site and the kit
follow the Role Profiles registry 0.4.1 (`role-profiles@v0.4.1`, commit
`a49e54b579025bff9afbe32b90c6a75771d4c6ee`). Kit version 0.7.0: the kit content changes. No generator code
changes; the only text change is the registry figures on the Projects page.

### Added

- Role Profiles page (`role-profile.html`, `en/role-profiles.html`): the Governo family shows seven
  profiles, with the new cards of `governo/revisore-architettura-cloud`,
  `governo/revisore-architettura-applicativa-dati`, `governo/revisore-test-qualita` and
  `governo/revisore-legale-compliance` (all 0.1.0, 9 tasks each). The profile count shown goes from 44 to
  48 (47 standard profiles plus the AI Coordinator).
- Kit: the folders of the four new reviewer profiles under `role-profiles/governo/`.

### Changed

- Kit: `CONTROLLORE.md` is the AI Coordinator profile 0.4.2 (was 0.4.1); `role-profiles/governo/FAMIGLIA.md`
  is 0.2.1 (was 0.2.0); `role-profiles/README.md` follows the registry 0.4.1.
- Projects page (`progetti.html`, `en/projects.html`), case of the method itself: the registry holds 47
  profiles in 8 families plus the AI Coordinator, with 420 catalogued tasks (it said 43 and 384), in Italian
  and English. The figures are counted from registry 0.4.1 and written in the text.
- The start prompt in `come-usarlo.html` and `en/how-to-use.html` carries the SHA-256 of the new kit; no
  other change on those pages.
- `manifest.json`: `version` 0.7.0, `kit.version` 0.7.0, and `kit.bundled` gives `registry` 0.4.1 and
  `ai_coordinator_profile` 0.4.2. `date` stays 2026-11-26.
- CI: `PROFILES_REF` in `site-build.yml` pins role-profiles v0.4.1
  (`a49e54b579025bff9afbe32b90c6a75771d4c6ee`).

### Fixed

- CI, `compliance.yml`: the local-path check removes http(s) URLs from the matched lines and matches
  again, so a path segment inside a URL is no longer flagged. The block is the one of `role-profiles`
  v0.4.1; the whole workflow file is now identical to that one (CR-005, CR-006). No served file changes
  because of it.

No page is added or removed. Compared with the deployed 0.6.0, the served files that change are the two Role
Profiles pages, the two start-prompt pages, the two Projects pages and the kit.

## [0.6.0] - 2026-11-26

The site and the kit follow the Role Profiles registry 0.3.0 (`role-profiles@v0.3.0`, commit
`adeedb4c940c637f93d46a9b58d22839e6dfee7a`). Kit version 0.6.0: the kit content changes. No generator
code changes; the only text change is the registry figures on the Projects page.

### Added

- Role Profiles page (`role-profile.html`, `en/role-profiles.html`): the Governo family shows three
  profiles, with the new cards of `governo/revisore-sicurezza` 0.1.0 and `governo/revisore-privacy` 0.1.0
  (9 tasks each). The profile count shown goes from 42 to 44 (43 standard profiles plus the AI
  Coordinator).
- Kit: `role-profiles/governo/revisore-sicurezza/` and `role-profiles/governo/revisore-privacy/`.

### Changed

- Kit: `CONTROLLORE.md` is the AI Coordinator profile 0.4.1 (was 0.4.0); `role-profiles/governo/FAMIGLIA.md`
  is 0.2.0 (was 0.1.0); `role-profiles/README.md` follows the registry 0.3.0.
- Projects page (`progetti.html`, `en/projects.html`), case of the method itself: the registry holds 43
  profiles in 8 families plus the AI Coordinator, with 384 catalogued tasks (it said 41 and 366), in Italian
  and English. The figures are counted from registry 0.3.0 and written in the text.
- The start prompt in `come-usarlo.html` and `en/how-to-use.html` carries the SHA-256 of the new kit; no
  other change on those pages.
- `manifest.json`: `version` 0.6.0, `kit.version` 0.6.0, and `kit.bundled` gives `registry` 0.3.0 and
  `ai_coordinator_profile` 0.4.1. `date` stays 2026-11-26.
- CI: `PROFILES_REF` in `site-build.yml` pins role-profiles v0.3.0
  (`adeedb4c940c637f93d46a9b58d22839e6dfee7a`).

No page is added or removed. Compared with the deployed 0.5.0, the served files that change are the two Role
Profiles pages, the two start-prompt pages, the two Projects pages and the kit.

## [0.5.0] - 2026-11-26

The site and the kit follow the Role Profiles registry 0.2.0 (`role-profiles@v0.2.0`, commit
`77ca4d0e80ac4c0fef441ae39ea141b117590eca`). Kit version 0.5.0: the kit content changes. The kit still contains no tools, and the site build does not
reference the tools repository.

### Added

- Role Profiles page (`role-profile.html`, `en/role-profiles.html`): the family **Governo** (Governance),
  with its one profile `governo/revisore-ai` 0.1.0, the AI Reviewer. The profile count shown goes from
  41 to 42 (41 standard profiles plus the AI Coordinator). The generator lists the families in a fixed
  table (`RP_FAM` in `generator/content.py`), so the family needed a new entry there: name and one-line
  description in Italian and English, and an icon. No other generator text changes.
- Kit: `role-profiles/governo/FAMIGLIA.md` and `role-profiles/governo/revisore-ai/` (the AI Reviewer
  profile), and the templates `role-profiles/_modello/business-analyst/` and
  `role-profiles/_modello/user-persona/`.

### Changed

- Role Profiles page: the cards of `analisi-funzionale/analista-funzionale` (0.1.0 → 0.2.0, 11 → 12
  tasks) and `analisi-funzionale/facilitatore-design-thinking` (0.1.0 → 0.2.0, 7 → 11 tasks) show their
  new short descriptions, task counts and first example tasks, read from `profilo.json` at registry 0.2.0.
  On the English page the facilitator's name becomes "Design Thinking Facilitator" (`nome_en` of the
  registry, glossary of the Guide 1.0.0-rc.2).
  Two example tasks of the analyst's card are replaced, because its catalogue changed. The card of
  `utente-simulato` (0.1.0 → 0.2.0) shows the same text as before.
- Kit: `CONTROLLORE.md` is the AI Coordinator profile 0.4.0 (was 0.3.0); `AVVIO.md` adds the paragraph on
  setting up the AI Reviewer; `role-profiles/README.md` and the files of the family `analisi-funzionale`
  (`FAMIGLIA.md`, `analista-funzionale`, `facilitatore-design-thinking`, `utente-simulato`) follow the
  registry 0.2.0.
- The start prompt in `come-usarlo.html` and `en/how-to-use.html` carries the SHA-256 of the new kit; no
  other change on those pages.
- `manifest.json`: `version` 0.5.0, `kit.version` 0.5.0, and `kit.bundled` gives `registry` 0.2.0 and
  `ai_coordinator_profile` 0.4.0.
- CI: `PROFILES_REF` in `site-build.yml` pins role-profiles v0.2.0
  (`77ca4d0e80ac4c0fef441ae39ea141b117590eca`).
- Projects page (`progetti.html`, `en/projects.html`), case of the method itself: it now says the registry holds 41 profiles in 8 families
  plus the AI Coordinator, with 366 catalogued tasks (it said 40, 7 and 350, the figures of registry
  0.1.1), in Italian and English. The numbers are written in the text, not read from the registry.
- `manifest.json`: `date` is the release date, 2026-11-26 (it stayed at 2026-11-25 in 0.4.1).

### Fixed

- Role Profiles page: a family with one profile shows the singular label, "1 profilo" / "1 profile",
  instead of "1 profili" / "1 profiles". The generator already had the singular label (`n1`) for the AI
  Coordinator tile; the family tile and pane now use it when the count is 1. The Governo family is the
  first with a single profile.

No page is added or removed. Compared with the deployed 0.4.1, the served files that change are the two Role
Profiles pages, the two start-prompt pages, the two Projects pages and the kit.

## [0.4.1] - 2026-11-26

### Fixed

- `manifest.json` gives the site version as a SemVer label of its own (`0.4.1`) instead of `0.3.0`, the
  label under which the 25 November 2026 deployment (0.4.0) was published (see 0.4.0, "Known deviation").

### Added

- `manifest.json` has a `kit` object: path, kit version (`0.4.0`, unchanged because the kit bytes did not
  change) and `bundled`, the versions of what the
  kit contains: `registry` (read from the `CHANGELOG.md` of the `role-profiles` checkout),
  `ai_coordinator_profile` (read from `controllore/CONTROLLORE.md`), `specification` (`0.3` when the
  withheld historical specification is supplied), and `guide` and `tools` as `null`, because the kit
  does not contain the Guide or the tools.
- This changelog, and the CI workflow `changelog.yml`.

### Changed

- The default output folder of the generator is `build/<site version>` instead of `build/0.3.0-candidata`.

No page and no kit byte changes: two builds from this commit differ from a build of `c696503` only in
`manifest.json`.

## [0.4.0] - 2026-11-25

Published as commit `c696503` of this repository; the tag `v0.4.0` will be applied retroactively to that
commit. Deployed on eiraman.tech during the restricted launch of 25 November 2026, built from commit `c696503` of
this repository with the withheld inputs (author photo, historical specification 0.3, 0.2 map pages)
supplied locally. Two builds were identical; 48 changed files and the manifest were uploaded by SFTP;
63 of 63 fingerprints matched over HTTPS; `.htaccess` answers 403. Online manifest SHA-256 `affbcab3…c6eb6a`.
Kit version 0.4.0, the first kit under the open licences.

### Known deviation

- The deployed `manifest.json` says `"version": "0.3.0"`, although the content changed. The correct
  version of that content is 0.4.0. The label is fixed in [0.4.1].

### Changed

- The site is generated from the public `site` repository instead of the private one.
- The "Chi sono" / "About" page became "Autore e comunità" / "Author & community", with the biography and
  the LinkedIn link confirmed by the Human Manager, and links to the community repositories.
- Licence notices: Guide texts CC BY-SA 4.0, Role Profiles CC BY 4.0, code Apache-2.0; the Eiraman name
  and logo are trademarks outside these licences (`brand/PROVENANCE.md`, TRADEMARK.md). Copies
  distributed up to 0.3.x keep CC BY-NC-ND 4.0 (texts) and MIT (scripts).
- Kit: `LICENSE.md` and `LEGGIMI.md` state the new licences; the AI Coordinator profile ships as a draft,
  not qualified.

The log does not list every changed page of this deployment; the list above gives the changes it names.

## [0.3.0] - 2026-11-25

Rebuilt site in four levels, first uploaded on 25 November 2026: 47 files matched their fingerprints over
HTTPS. The orphan 0.2 files `diagramma.html`, `en/diagram.html` and `brand/eiraman.png` were removed; a
copy of the 0.2 site was kept before the upload.

### Added

- 32 pages in Italian and English on four levels, following the Golden Circle (why, how, what), a sober
  palette, the recoloured logo and a "What's new" page; the generator (`generator/`).
- Pages on AI Squads and Scrum, composable architecture and discovery with Design Thinking, and the
  specification 0.3.

### Known deviation: republished under the same label

On 25 November 2026 the site was republished many times with new content and the label stayed 0.3.0.
Under the current rules each of these would have been a MINOR or PATCH version. The log records, in order:

- the opening sentence of the home page restored (47 files);
- a new home page with "The pearl of love" and the page "Frameworks rethought", then the first 0.3 home
  page restored (49 files);
- the tone review of the whole site, with a text home page, the Levels page and costs (49 files);
- the home page drawing "Vision → Mandate → AI Squad → Evidence → Service in production", "AI Squad"
  instead of "squad of agents", and the roles renamed to "Human Manager" and "AI Coordinator" (49 files);
- the page "Come usarlo" / "How to use it" and the updated specification (51 files);
- the animated guide on "How to use it", the "Role Profiles" page, Digital Seniority in the specification
  and the downloadable kit `kit/eiraman-kit.zip`, holding 103 files with texts under CC BY-NC-ND 4.0 and
  scripts under MIT (54 site files);
- "How to use it" in five steps, with "Describe your request" (54 files);
- "Projects" instead of "Data", and the Role Profile families as expandable tiles (56 files);
- low-cost fixes after the critical review: text fixes, the kit SHA-256 in the start prompt, a generated
  `.htaccess` (HTTPS, canonical domain, security headers, no directory listing), `robots.txt` and
  `sitemap.xml` (58 files, manifest `ef1c965e…d9faef`);
- a favicon, then the link preview image;
- the statement on the Deny mechanism and the start from the kit (63 files, manifest `cdca01a6…e8f0f5`);
- the reason for "Bad news first" (63 files, manifest `5f21b3be…33ffc9`);
- the IBM Plex typeface replaced by Barlow and Barlow Condensed, and "complacent" replaced by "flattering"
  in the English translation of the specification (63 files, manifest `3af02f32…0664c7`).

The log does not give every intermediate manifest, so these states cannot all be rebuilt from it.

## [0.2.0] - 2026-11-24

First site online on eiraman.tech: bilingual (Italian at the root, English in `/en/`), 10 pages, desktop
and mobile, light and dark theme. 15 files uploaded by SFTP with a dedicated key and checked against the
manifest over HTTPS. Owner shown: Paolo Ungari, all rights reserved. An independent review asked for
corrections R1–R6: R2–R6 were applied before publication, and R1 (the owner named in the footer) was
closed by the owner's choice: Paolo Ungari, all rights reserved.

## [0.1.0] - 2026-11-24

Static distribution generated from commit `a984dca` of the then-public project repository: eight files,
identical across two builds, with a manifest of fingerprints. The log records the package as prepared and
verified; the external HTTPS check then found the hosting provider's "under construction" page, and it does
not record that 0.1.0 itself went online.

[Unreleased]: https://github.com/eiraman/site/compare/v0.13.1...main
[0.13.1]: https://github.com/eiraman/site/compare/v0.13.0...v0.13.1
[0.13.0]: https://github.com/eiraman/site/compare/v0.12.1...v0.13.0
[0.12.1]: https://github.com/eiraman/site/compare/v0.12.0...v0.12.1
[0.12.0]: https://github.com/eiraman/site/compare/v0.11.0...v0.12.0
[0.11.0]: https://github.com/eiraman/site/compare/v0.10.2...v0.11.0
[0.10.2]: https://github.com/eiraman/site/compare/v0.10.1...v0.10.2
[0.10.1]: https://github.com/eiraman/site/compare/v0.10.0...v0.10.1
[0.10.0]: https://github.com/eiraman/site/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/eiraman/site/compare/v0.8.1...v0.9.0
[0.8.1]: https://github.com/eiraman/site/compare/v0.8.0...v0.8.1
[0.8.0]: https://github.com/eiraman/site/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/eiraman/site/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/eiraman/site/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/eiraman/site/compare/v0.4.1...v0.5.0
[0.4.1]: https://github.com/eiraman/site/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/eiraman/site/releases/tag/v0.4.0
