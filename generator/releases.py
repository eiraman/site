# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Releases of the Eiraman method: the single source of the "Versions" page and of the note on the home page (CR-041).

Everything the site says about releases comes from this file. If the publication (a Do of the Human Manager) falls on another day, set
RC10_DATE and regenerate: both languages follow.
"""
import datetime

RC8_DATE = "2026-12-05"   # date of the rc.8 release (CR-047)
RC9_DATE = "2026-12-18"   # planned date of the publication (CR-057, CR-058, CR-059)
RC10_DATE = "2026-12-28"  # planned date of the publication (CR-060, CR-061); the publisher corrects it if the Do falls on another day. The single constant of the latest release date.
LATEST_GUIDE = "1.0.0-rc.10"

# Versions of the artefacts in each release (rc.7: CR-041, 28 November 2026).
ARTEFACTS = {
    "rc.10": [  # (key, version, state): CR-060, CR-061, 28 December 2026; only the Guide, the registry, the AI Coordinator, the AI Manager, passo.py, the site and the kit change
        ("guide", "1.0.0-rc.10", ""), ("guide_it", "1.0.0-rc.10+it.1", ""),
        ("registry", "0.17.0", ""), ("coordinator", "0.26.0", ""), ("manager_ai", "0.10.0", ""), ("scrum_master", "0.5.0", ""),
        ("seniority", "0.5.2", ""), ("wire", "0.7.0", ""), ("template", "0.4.0", ""), ("tools", "0.6.2", ""),
        ("passo", "0.12.0", ""), ("registra_agente", "0.6.0", ""), ("valida_wire", "0.7.0", ""), ("framework", "0.4.0", ""),
        ("site", "0.17.0", ""), ("kit", "0.16.0", ""),
    ],
    "rc.9": [  # (key, version, state): CR-057, CR-058, CR-059, 18 December 2026; "tools" is the tools repository (unchanged, TOOLS_REF 0.6.2), the three scripts are the copies kept in the registry; the AI Scrum Master, the Digital Seniority map and the Extended Framework are unchanged
        ("guide", "1.0.0-rc.9", ""), ("guide_it", "1.0.0-rc.9+it.1", ""),
        ("registry", "0.16.0", ""), ("coordinator", "0.25.0", ""), ("manager_ai", "0.9.0", ""), ("scrum_master", "0.5.0", ""),
        ("seniority", "0.5.2", ""), ("wire", "0.7.0", ""), ("template", "0.4.0", ""), ("tools", "0.6.2", ""),
        ("passo", "0.11.0", ""), ("registra_agente", "0.6.0", ""), ("valida_wire", "0.7.0", ""), ("framework", "0.4.0", ""),
        ("site", "0.16.0", ""), ("kit", "0.15.0", ""),
    ],
    "rc.8": [  # (key, version, state): CR-047, 5 December 2026; registry, coordinator, manager_ai, scrum_master, wire, passo, registra_agente, site and kit updated on 6 December 2026 by CR-052 (executive Manager View) and CR-053, CR-054, CR-055 (reading maps, time and rework, working memory); "tools" is the tools repository (unchanged, TOOLS_REF 0.6.2), the three scripts are the copies kept in the registry
        ("guide", "1.0.0-rc.8", ""), ("guide_it", "1.0.0-rc.8+it.1", ""),
        ("registry", "0.15.0", ""), ("coordinator", "0.24.0", ""), ("manager_ai", "0.8.0", ""), ("scrum_master", "0.5.0", ""),
        ("seniority", "0.5.2", ""), ("wire", "0.6.1", ""), ("tools", "0.6.2", ""),
        ("passo", "0.10.0", ""), ("registra_agente", "0.6.0", ""), ("valida_wire", "0.7.0", ""), ("framework", "0.4.0", ""),
        ("site", "0.15.0", ""), ("kit", "0.14.0", ""),
    ],
    "rc.7": [  # (key, version, state)
        ("guide", "1.0.0-rc.7", ""), ("guide_it", "1.0.0-rc.7+it.1", ""),
        ("registry", "0.12.0", ""), ("coordinator", "0.21.6", ""), ("manager_ai", "0.5.3", ""),
        ("seniority", "0.5.2", ""), ("wire", "0.5.2", ""), ("tools", "0.6.2", ""), ("framework", "0.4.0", ""),
        ("site", "0.12.0", ""), ("kit", "0.11.0", ""),
    ],
    "rc.6": [("guide", "1.0.0-rc.6", ""), ("guide_it", "1.0.0-rc.6+it.1", ""), ("registry", "0.11.0", ""),
             ("coordinator", "0.13.0", ""), ("tools", "0.5.0", ""), ("framework", "0.3.0", ""),
             ("site", "0.11.0", ""), ("kit", "0.10.0", "")],
}

ART_LABEL = {
    "it": dict(guide="Guida (inglese, testo di riferimento)", guide_it="Guida, traduzione italiana", registry="Registro dei Role Profile",
               coordinator="Coordinatore AI", manager_ai="Manager AI", scrum_master="Scrum Master AI", seniority="Mappa della Seniority Digitale", wire="Eiraman Wire", template="Modello dei profili", tools="Strumenti (Tools)",
               passo="passo.py", registra_agente="registra_agente.py", valida_wire="valida_wire.py",
               framework="Framework esteso", site="Sito", kit="Kit"),
    "en": dict(guide="Guide (English, reference text)", guide_it="Guide, Italian translation", registry="Role Profiles registry",
               coordinator="AI Coordinator", manager_ai="AI Manager", scrum_master="AI Scrum Master", seniority="Digital Seniority map", wire="Eiraman Wire", template="Profile template", tools="Tools",
               passo="passo.py", registra_agente="registra_agente.py", valida_wire="valida_wire.py",
               framework="Extended Framework", site="Site", kit="Kit"),
}

MONTHS = {
    "it": ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
}

def fmt_date(iso, lang):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {MONTHS['it'][d.month-1]} {d.year}" if lang == "it" else f"{d.day} {MONTHS['en'][d.month-1]} {d.year}"

# Releases, newest first. "date" None means: the date of the latest constant. Items are plain-language news for a business reader.
RELEASES = [
    dict(id="rc.10", guide="1.0.0-rc.10", date=RC10_DATE, state="",
         intro=dict(it="Decima release candidate della Guida. È la release candidate corrente e non è misurata.",
                    en="Tenth release candidate of the Guide. It is the current release candidate and it is not measured."),
         news=dict(
             it=[("Che cosa arriva sempre a te",
                  "Arrivano sempre a te, e il Manager AI non le decide al posto tuo: l'approvazione del primo mandato, le materie che il mandato ti riserva, l'accettazione o il rifiuto del risultato. Come prima, anche un tetto di spesa più alto, i cambi di ciò che hai chiesto o della sicurezza scelta, la Visione quando l'esito della Scoperta non è «convergente» e le informazioni critiche che non possono essere assunte. Nella modalità informativa i dati personali e i terzi non ti arrivano come Do per questo solo motivo. Le altre decisioni, porte a una via comprese, le prende il Manager AI entro il mandato. Solo il primo mandato è riservato a te: le modifiche successive le decide il Manager AI entro la delega, anche quando cambiano la delega o le materie riservate, e le vedi nella Vista del Manager; un tetto di spesa più alto e i cambi di ciò che hai chiesto o della sicurezza restano a te. È una regola più restrittiva per il Manager AI, voluta dal Manager umano dopo il riscontro di un lettore. Ha dei limiti: lo strumento controlla solo l'approvazione del primo mandato e non che le parole registrate siano della persona, non riconosce le materie riservate e non registra l'accettazione del risultato; la regola non è stata provata su un progetto reale; la proposta di modifica (RFC 0010) è stata accettata il 28 dicembre 2026.")],
             en=[("What always reaches you",
                  "These always reach you, and the AI Manager does not decide them in your place: the approval of the first mandate, the matters that the mandate reserves to you, the acceptance or rejection of the result. As before, also a higher spending cap, a change of what you asked or of the security you chose, the Vision when the Discovery outcome is not “convergent” and critical information that cannot be assumed. In the informative mode personal data and third parties do not reach you as a Do on that ground alone. The AI Manager takes the other decisions, one-way doors included, within the mandate. Only the first mandate is reserved to you: the AI Manager decides later changes within the delegation, even when they change the delegation or the reserved matters, and you see them in the Manager View; a higher spending cap and changes of what you asked or of the security stay with you. It is a more restrictive rule for the AI Manager, wanted by the Human Manager after a reader's feedback. It has limits: the tool checks only the approval of the first mandate, not that the words recorded are the person's, it does not recognise reserved matters and does not record the acceptance of the result; the rule has not been tried on a real project; the change proposal (RFC 0010) was accepted on 28 December 2026.")])),
    dict(id="rc.9", guide="1.0.0-rc.9", date=RC9_DATE, state="",
         intro=dict(it="Nona release candidate della Guida, con i cambiamenti dal 6 dicembre in poi. Non è misurata. Le regole nascono da richieste del Manager umano (triage dei rilievi, mappa delle dipendenze) e da un mese di lavoro su un progetto pilota reale (le tredici lezioni); le regole scritte non sono ancora state esercitate su un progetto reale.",
                    en="Ninth release candidate of the Guide, with the changes made from 6 December onwards. It is not measured. The rules come from requests of the Human Manager (triage of findings, dependency map) and from a month of work on a real pilot project (the thirteen lessons); the written rules have not yet been exercised on a real project."),
         news=dict(
             it=[("Il Manager AI smista i rilievi di revisione",
                  "Il revisore indipendente dà a ogni rilievo una classe: bloccante, mandatorio o facoltativo. Il Coordinatore AI consegna al Manager AI un solo rapporto per candidata, e il Manager AI sceglie per ogni rilievo una di quattro vie: portarlo a te, eseguirlo ora, rimandarlo alla versione successiva, ignorarlo. Per un rilievo mandatorio costoso stima prima il costo. Ogni scelta è registrata con la legge applicata e il motivo, e un nuovo giro di correzione parte solo per i rilievi da eseguire. I rilievi rimandati stanno in un elenco visibile nella Vista del Manager. Restano a te ciò che cambia quanto hai chiesto, il tetto di spesa e la sicurezza scelta. La Guida ammette ora un'eccezione: il Manager AI può far chiudere un pacchetto con un rilievo rimandato o ignorato, anche con un controllo obbligatorio non superato, ma solo registrando la scelta. Nella modalità bloccante le regole di sicurezza del §14 non si derogano così, e un rilievo bloccante si rimanda o si ignora solo dopo averlo riclassificato. È una regola più debole di prima, introdotta per decisione del Manager umano."),
                 ("La mappa delle dipendenze e la verifica di completezza",
                  "Il progetto tiene una mappa versionata di ciò che ogni componente usa e di ciò che lo usa. La produce il Design e la aggiorna la costruzione insieme al codice. Prima di aprire un pacchetto che cambia qualcosa, il Coordinatore AI ricava dalla mappa l'elenco degli impatti e lo mette nell'ordine di lavoro; prima di chiuderlo verifica che ogni voce sia trattata e che nessun riferimento sia rimasto nella forma vecchia. L'esito entra nel rapporto per il Manager AI e il revisore lo controlla."),
                 ("Tredici lezioni dall'esperienza",
                  "Dove un ruolo produce e un altro rivede, decide un terzo, di norma il Manager AI: il revisore dà rilievi e non chiude né respinge. Chi decide riceve la storia dei giri di correzione e una condizione di arresto, e controlla prima che un rilievo sia fondato. Il modello di profilo ha una sezione «Risultato atteso», obbligatoria per i ruoli che producono o rivedono, con un esempio o le classi di difetto da trovare; i profili esistenti non l'hanno ancora, e fino ad allora l'ordine rimanda a un esempio. Una correzione dice che cosa toglie prima di aggiungere. Una regola ha un solo testo e gli altri lo citano. Un messaggio che non supera il controllo di forma non si butta: se ne conserva il contenuto e si rifà solo la forma, una volta. Prima di dare un ordine il Coordinatore AI controlla che ogni azione richiesta abbia uno strumento. Il tetto ai giri di correzione resta l'ultima salvaguardia: prima si controlla che chi decide veda la storia, che il registro dica che cosa è successo e che l'arresto funzioni e sia stato provato. Una modifica a un profilo si prova su casi scritti, con il vecchio e il nuovo profilo a confronto. Alla terza correzione dello stesso componente si fa un solo controllo delle cause comuni e un solo rilascio. Il progetto ha una scheda comune (che cos'è il prodotto, per chi è, come si chiamano le cose), che non ricevono i ruoli indipendenti. Lo stato di un lavoro delegato si legge dai file prodotti e dalle righe del registro, non da una dichiarazione. Solo una lezione tocca uno strumento (ogni rilievo cita il punto del prodotto e il criterio); le altre stanno nei testi e gli strumenti non le controllano. Le regole sono una prova: non è dichiarato alcun beneficio misurato, e il nuovo comportamento degli strumenti è stato provato solo su un progetto di prova, non su uno reale."),
                 ],
             en=[("The AI Manager sorts the review findings",
                  "The independent reviewer gives every finding a class: blocking, mandatory or optional. The AI Coordinator hands the AI Manager one report per candidate, and the AI Manager chooses one of four ways for each finding: bring it to you, have it executed now, defer it to the next version, ignore it. For a costly mandatory finding it estimates the cost first. Every choice is recorded with the law applied and the reason, and a new correction round starts only for the findings to be executed. The deferred findings are in a list visible in the Manager View. What changes what you asked, the spending cap and the security you chose stay with you. The Guide now allows one exception: the AI Manager may have a package closed with a deferred or ignored finding, even with a mandatory check not passed, but only by recording the choice. In the blocking mode the security rules of §14 cannot be waived this way, and a blocking finding is deferred or ignored only after it has been reclassified. It is a weaker rule than before, introduced by decision of the Human Manager."),
                 ("The dependency map and the completeness check",
                  "The project keeps a versioned map of what each component uses and what uses it. Design produces it and construction updates it together with the code. Before opening a package that changes something, the AI Coordinator derives from the map the list of impacts and puts it in the work order; before closing it, it checks that every item is treated and that no reference is left in the old form. The outcome goes into the report for the AI Manager, and the reviewer checks it."),
                 ("Thirteen lessons from experience",
                  "Where one role produces and another reviews, a third decides, normally the AI Manager: the reviewer gives findings and does not close or reject. The decider receives the history of the correction rounds and a stop condition, and first checks that a finding is grounded. The profile template has a section “Risultato atteso” (expected result), mandatory for the roles that produce or review, with an example or the classes of defect to find; the existing profiles do not have it yet, and until they do the order points to an example. A correction says what it removes before it adds. A rule has one text and the others cite it. A message that fails the format check is not thrown away: its content is kept and only the form is redone, once. Before giving an order the AI Coordinator checks that every requested action has a tool. The cap on correction rounds stays the last safeguard: first it is checked that the decider sees the history, that the register says what happened and that the stop works and has been tried. A change to a profile is tried on written cases, with the old and the new profile compared. At the third correction of the same component there is a single check of the common causes and a single release. The project has a shared sheet (what the product is, who it is for, what things are called), which the independent roles do not receive. The state of a delegated work is read from the files produced and the lines of the register, not from a declaration. Only one lesson touches a tool (every finding cites the point of the product and the criterion); the others are in the texts and the tools do not check them. The rules are a trial: no measured benefit is claimed, and the new behaviour of the tools has been tried on a scratch project only, not on a real one."),
                 ])),
    dict(id="rc.8", guide="1.0.0-rc.8", date=RC8_DATE, state="",
         intro=dict(it="Ottava release candidate della Guida, con i cambiamenti dal 28 novembre in poi. Non è misurata. Le dodici regole nuove vengono dall'esperienza di un progetto reale.",
                    en="Eighth release candidate of the Guide, with the changes made from 28 November onwards. It is not measured. The twelve new rules come from the experience of a real project."),
         news=dict(
             it=[("Chi continua riceve ciò che chi chiude lascia",
                  "Ogni Work Package, e la Scoperta, il proof of concept e il Design, si chiudono con un handover abstract, una sintesi di consegna in formato fisso, e gli strumenti controllano che nessun campo sia vuoto. Chi apre un Work Package dichiara da quali altri dipende, e gli strumenti mettono la loro sintesi nell'ordine di lavoro degli agenti che continuano."),
                 ("La memoria del progetto",
                  "Il progetto tiene un registro delle lezioni, una riga per ogni Work Package chiuso. Lo ricevono i ruoli che lavorano nel contesto del progetto e non quelli che devono restare indipendenti, come i revisori, i tester che verificano e i giudici: a loro vanno solo i file di prodotto citati dalle sintesi."),
                 ("Costruzione e revisione che convergono",
                  "I criteri di revisione, con uno o due casi d'esempio, si fissano prima della costruzione. Il revisore tiene altri casi, che il costruttore non vede, e fa almeno un controllo negativo; al costruttore arriva la causa del rifiuto, non l'elenco dei casi. Ogni difetto respinto diventa un controllo permanente. Il mandato fissa il numero massimo di giri di correzione; quando sono esauriti, la scelta va al Manager AI."),
                 ("Prove su dati separati",
                  "Prima di ogni build di prova si registrano una prova positiva e una negativa che i dati e le impostazioni di test sono separati dai tuoi dati e dalle tue impostazioni reali. Senza questa prova l'ambiente non avvia la build."),
                 ("Un ordine di revisione preciso, e gli organici",
                  "L'ordine di revisione di un Work Package di costruzione indica che cosa si verifica, l'affermazione da verificare e il file con cui verificarla. Il Design si chiude con la verifica dei ruoli che servono alla costruzione e di quelli che mancano nel registro."),
                 ("Meno messaggi per te, e una prova d'uso",
                  "Fuori dalla Vista del Manager, il Manager AI ti scrive solo per una decisione riservata a te, a fine fase o per un incidente. Quando un criterio di accettazione è un tuo giudizio d'uso, la prima consegna è una breve prova per te."),
                 ("Rilettura del testo",
                  "Refusi e ripetizioni corretti nella Guida e nel sito, senza cambiare il significato."),
                 ("La Vista del Manager diventa executive",
                  "La Vista ha due sole parti: «In evidenza», da una a quattro notizie in ordine di valore (una decisione che serve a te, una cattiva notizia, l'avanzamento con la spesa sul tetto, una decisione presa dal Manager AI), e «Il resto in breve», al massimo 300 parole. L'elenco completo, con ogni iniziativa del Manager AI e le tue decisioni, sta in una pagina di storico, a un clic. Lo strumento rifiuta una Vista fuori forma e non scrive nulla."),
                 ("Mappe di lettura, lavoro in parallelo e memoria di lavoro",
                  "Ogni Role Profile ha una mappa di lettura: che cosa il ruolo legge subito, che cosa solo in una data situazione, che cosa mai. I Work Package pronti, con file dichiarati e distinti, partono insieme; le verifiche di una candidata partono insieme, con un solo giro di correzione. Un rifiuto indica la classe del difetto, e al secondo rifiuto sulla stessa classe chi costruisce cambia approccio. Il Manager AI e il Coordinatore AI tengono un breve file di memoria di lavoro: un contesto lungo non chiede più un riavvio, che resta solo per una sessione persa o rotta. La memoria di lavoro è stata provata solo con eventi simulati, non su un riassunto reale. Le regole sono una prova: non è dichiarato alcun beneficio misurato.")],
             en=[("Whoever continues receives what whoever closes leaves",
                  "Every Work Package, and Discovery, proof of concept and Design, close with a handover abstract, a summary of the handover in a fixed format, and the tools check that no field is empty. Whoever opens a Work Package declares which others it depends on, and the tools put their abstracts into the work order of the agents that continue."),
                 ("The memory of the project",
                  "The project keeps a lessons register, one line for each closed Work Package. It goes to the roles that work within the project's context and not to those that must stay independent, such as reviewers, testers acting as verifiers and judges: they get only the product files that the abstracts cite."),
                 ("Construction and review that converge",
                  "Review criteria, with one or two example cases, are fixed before construction. The reviewer keeps other cases, which the builder does not see, and runs at least one negative control; the builder receives the cause of a rejection, not the list of cases. Every defect a review rejects becomes a permanent check. The mandate sets the maximum number of correction rounds; when they are exhausted, the choice goes to the AI Manager."),
                 ("Proof on separate data",
                  "Before any trial build, a positive and a negative proof are recorded that test data and settings are separate from your real ones. Without that proof the environment does not start the build."),
                 ("A precise review order, and staffing",
                  "The review order of a construction Work Package states what is under review, the claim to verify and the file against which to verify it. Design closes with a check of the roles that construction needs and of those missing from the registry."),
                 ("Fewer messages to you, and a trial of use",
                  "Outside the Manager View, the AI Manager writes to you only for a decision reserved to you, at a phase closure or on an incident. When an acceptance criterion is your own judgment of use, the first delivery is a short trial for you."),
                 ("Proofreading",
                  "Typos and repetitions corrected in the Guide and on the site, with no change of meaning."),
                 ("The Manager View becomes executive",
                  "The View has two parts only: “In evidenza” (In evidence), one to four items ranked by value (a decision you need to take, bad news, progress with spend against the cap, a decision the AI Manager took), and “Il resto in breve” (The rest in brief), at most 300 words. The full list, with every initiative of the AI Manager and your decisions, is on a history page, one click away. The tool refuses a View that is out of form and writes nothing."),
                 ("Reading maps, parallel work and working memory",
                  "Every Role Profile has a reading map: what the role reads at once, what only in a given situation, what never. Ready Work Packages, with declared and disjoint files, start together; the verifications of a candidate start together, with one correction round. A rejection states the class of the defect, and at the second rejection on the same class the builder changes approach. The AI Manager and the AI Coordinator keep a short working-memory file: a long context no longer asks for a restart, which stays only for a lost or broken session. The working memory has been tested with simulated events only, not on a real summary. The rules are a trial: no measured benefit is claimed.")])),
    dict(id="rc.7", guide="1.0.0-rc.7", date="2026-11-28", state="",
         intro=dict(it="Settima release candidate della Guida, con i cambiamenti dal 27 novembre in poi. Non è misurata.",
                    en="Seventh release candidate of the Guide, with the changes made from 27 November onwards. It is not measured."),
         news=dict(
             it=[("Una piramide di Seniority Digitale",
                  "Il lavoro va, per quanto possibile, ai modelli più piccoli e meno costosi; i modelli più capaci restano per ciò che lo richiede, e chi controlla lavora un livello sopra chi esegue. Il livello sale solo per una causa registrata. Anche lo sforzo di ragionamento è assegnato per livello: meno ragionamento dove si lavora a cicli di revisione."),
                 ("Il Manager AI",
                  "Rappresenta il Manager umano dentro la delega e ha come unico vincolo quattro leggi in ordine di priorità. Decide entro il mandato, anche le porte a una via; porta alla persona la spesa oltre il tetto, i cambi di richiesta o di sicurezza e la Visione senza esito «convergente». Sostituisce l'Interprete, che non è mai stato rilasciato."),
                 ("Eiraman Wire",
                  "Un dialetto conciso e fisso con cui gli agenti si scrivono, per ridurre ciò che ogni agente rilegge e quindi il costo. Obblighi e divieti restano sempre scritti a parole; ciò che legge una persona resta in linguaggio di business."),
                 ("Scoperta e Design proporzionati e iterativi",
                  "Il numero di ruoli e di giri segue la dimensione del progetto e può scendere sotto i cinque ruoli della Scoperta (un'eccezione dichiarata, a cui il kit verrà allineato); ogni iterazione è piccola e a fine iterazione il Manager AI decide se servono integrazioni. Il giudice della Scoperta valuta la sostanza (sappiamo abbastanza per costruire ciò che è stato chiesto?) e ha tre esiti: convergente, convergente con riserve, non convergente. La Visione la decide il Manager AI se l'esito è «convergente»; negli altri casi va al Manager umano."),
                 ("Il Design considera amministrazione e dati; la prova di fattibilità è vera",
                  "Se il prodotto tratta dati di persone, il Design prevede le funzioni di amministrazione e di gestione dei dati, con criteri di accettazione che l'utente può verificare e che diventano i test. La prova di fattibilità è uno script minimo eseguito, mai solo scritto sulla carta."),
                 ("La Vista del Manager corretta",
                  "Stima di costo, fase, accettazione e pubblicazione sempre indicate, termini del metodo spiegati, albero di fasi, task e squadre.")],
             en=[("A pyramid of Digital Seniority",
                  "Work goes, as far as possible, to smaller and cheaper models; the most capable models are kept for what needs them, and whoever checks works one level above whoever executes. A level rises only for a recorded cause. The reasoning effort is also set by level: less reasoning where work runs in review cycles."),
                 ("The AI Manager",
                  "It represents the Human Manager within the delegation and its only constraint is four laws in order of priority. It decides within the mandate, one-way doors included; it brings to the person any spending above the cap, any change of what was asked or of the security chosen, and a Vision without a “convergent” outcome. It replaces the Interpreter, which was never released."),
                 ("Eiraman Wire",
                  "A fixed, concise dialect that agents use to write to each other, to cut what every agent re-reads and so the cost. Obligations and prohibitions are always written in words; what a person reads stays in business language."),
                 ("Proportional and iterative Discovery and Design",
                  "The number of roles and rounds follows the size of the project and may go below the five Discovery roles (a declared exception, to which the kit will be aligned); each iteration is small and at its end the AI Manager decides whether more is needed. The Discovery judge assesses substance (do we know enough to build what was asked?) and has three outcomes: convergent, convergent with reservations, not convergent. The AI Manager decides the Vision when the outcome is “convergent”; otherwise it goes to the Human Manager."),
                 ("Design covers administration and data; the proof of concept is real",
                  "If the product handles data about people, the Design includes the administration and data-management functions, with acceptance criteria the user can check and that become the tests. The proof of concept is a minimal script that is run, never only written on paper."),
                 ("The Manager View, corrected",
                  "Cost estimate, phase, acceptance and publication always shown, method terms explained, a tree of phases, tasks and teams.")])),
    dict(id="rc.6", guide="1.0.0-rc.6", date="2026-11-27", state="",
         intro=dict(it="Sesta release candidate. Non misurata.", en="Sixth release candidate. Not measured."),
         news=dict(
             it=[("Il ruolo manageriale si estende alla sicurezza",
                  "Chi delega sa che cosa il compito comporta per sicurezza, privacy e conformità, tramite la classificazione e il Security Officer."),
                 ("Il metodo si applica a sé stesso e si misura",
                  "Ogni regola è un'ipotesi da misurare contro una baseline, cioè gli stessi compiti senza il metodo; chi mantiene il metodo ha l'obbligo di misurarlo."),
                 ("Traduzione italiana", "Traduzione italiana curata della Guida, con il testo inglese che resta quello di riferimento.")],
             en=[("The managerial role extends to security",
                  "Whoever delegates knows what the task implies for security, privacy and compliance, through the classification and the Security Officer."),
                 ("The method applies to itself and is measured",
                  "Each rule is a hypothesis measured against a baseline, the same tasks without the method; those who maintain the method must measure it."),
                 ("Italian translation", "A curated Italian translation of the Guide; the English text remains the reference.")])),
    dict(id="rc.5", guide="1.0.0-rc.5", date="2026-11-27", state="",
         intro=dict(it="Quinta release candidate.", en="Fifth release candidate."),
         news=dict(
             it=[("Due modalità di classificazione: informativa e bloccante",
                  "Per l'uso personale la classificazione informa e registra, e la persona risponde di procedere; nei contesti di lavoro e organizzativi, nel dubbio, blocca. L'organizzazione può imporre la modalità bloccante.")],
             en=[("Two classification modes: informative and blocking",
                  "For personal use the classification informs and records, and the person answers for proceeding; in work and organisational contexts, in doubt, it blocks. An organisation may impose the blocking mode.")])),
    dict(id="rc.1-rc.4", guide="1.0.0-rc.1 – 1.0.0-rc.4", date="2026-11-26", state="",
         intro=dict(it="Prime quattro release candidate, tutte il 26 novembre.", en="First four release candidates, all on 26 November."),
         news=dict(
             it=[("Dalla specifica 0.3 alla Guida", "Il metodo passa dalla specifica 0.3 alla Guida, con una revisione critica e le prime correzioni."),
                 ("Esecuzione sopra il livello qualificato", "Con una decisione registrata del Manager umano, un progetto di classe 1 può girare in un'adozione qualificata al livello 0.")],
             en=[("From specification 0.3 to the Guide", "The method moves from specification 0.3 to the Guide, with a critical review and the first corrections."),
                 ("Running above the qualified level", "By a recorded decision of the Human Manager, a class 1 project may run in an adoption qualified at level 0.")])),
]

HOME_NOTE = dict(
    it=dict(pre="Ultima versione", body="Guida {v} · {d}", more="Le novità", cand="release candidate"),
    en=dict(pre="Latest version", body="Guide {v} · {d}", more="What is new", cand="release candidate"),
)

PAGE = dict(
    it=dict(title="Versioni · Eiraman", desc="Le versioni del metodo Eiraman, dalla più recente: che cosa è cambiato, in parole semplici, e che cosa non è stato misurato.",
            h1="Le versioni del metodo", why="Un metodo che governa il lavoro dell'AI deve dire che cosa cambia da una versione all'altra e che cosa è stato provato.",
            how_h="Come leggerle", how="Ogni versione indica la data e le novità principali, scritte per chi gestisce il lavoro e non per chi lo programma. Le versioni sono release candidate: non sono ancora in vigore e non sono misurate. Il registro completo, riga per riga, è nel CHANGELOG di ogni repository.",
            what_h="Le versioni", news="Le novità", arte="Versioni dei componenti",
            cand="release candidate", date_note="La data della release candidate più recente sarà confermata alla pubblicazione.", full="CHANGELOG della Guida", crumb="Versioni"),
    en=dict(title="Versions · Eiraman", desc="The versions of the Eiraman method, newest first: what changed, in plain words, and what has not been measured.",
            h1="Versions of the method", why="A method that governs the work of AI must say what changes from one version to the next and what has been proved.",
            how_h="How to read them", how="Each version gives its date and the main news, written for those who manage the work, not for those who program it. The versions are release candidates: they are not yet in force and not measured. The complete record, line by line, is in the CHANGELOG of each repository.",
            what_h="The versions", news="What is new", arte="Versions of the components",
            cand="release candidate", date_note="The date of the latest release candidate will be confirmed at publication.", full="Guide CHANGELOG", crumb="Versions"),
)
CHANGELOG_URL = "https://github.com/eiraman/guide/blob/main/CHANGELOG.md"

# AI Manager and Eiraman Wire on the method page (CR-041, "Dai spazio al manager AI e Wire nei metodi").
# Source: Role Profile governo/manager-ai 0.10.0 and _dialetto/WIRE.md 0.7.0 of the registry 0.17.0. Vendor-neutral; no measured benefit is claimed.
MGRWIRE = dict(
    it=dict(
        id="manager-ai-wire", tag="Delega e linguaggio", h="Il Manager AI e il linguaggio tra gli agenti",
        p="Due novità introdotte con la versione 1.0.0-rc.7 e aggiornate fino alla rc.10: chi ti rappresenta nella delega e come gli agenti si parlano tra loro. Entrambe vengono da pratiche di management note.",
        cards=[
            dict(ic="manager", tone="ai", h="Il Manager AI", cands="Che cos'è",
                 what="Un agente che rappresenta il Manager umano dentro il progetto: è l'unico a parlare con te, scrive per te la Vista del Manager senza il gergo del metodo e decide in tua vece entro il mandato. Fuori dalla Vista del Manager ti scrive solo per una decisione riservata a te, a fine fase o per un incidente.",
                 why="Perché è la delega di un manager: a un vice si danno priorità e non procedure, e si chiede il rendiconto. Così il tuo tempo, che è quello che conta, viene speso solo per ciò che richiede il tuo intervento.",
                 does="Il suo unico vincolo sono quattro leggi in ordine di priorità: completare il compito nel miglior modo che il contesto consente (le informazioni ricevute, la sicurezza scelta, il budget); contare il tempo della persona e non quello degli agenti; contenere la spesa; seguire il metodo. Tutto il resto ne discende. Arrivano sempre a te, e non le decide lui: l'approvazione del primo mandato, le materie che il mandato ti riserva (nella modalità informativa i dati personali e i terzi non ti arrivano come Do per questo solo motivo), l'accettazione o il rifiuto del risultato, la spesa oltre il tetto, ogni cambio di ciò che hai chiesto o della sicurezza scelta, la Visione quando l'esito della Scoperta non è «convergente» e le informazioni critiche che non può assumere; le altre decisioni, anche le porte a una via, le prende lui entro il mandato e le registra come sue, con la legge applicata. Dei rilievi di una revisione indipendente sceglie per ciascuno se portarlo a te, eseguirlo ora, rimandarlo alla versione successiva o ignorarlo, e registra la scelta con la legge e il motivo. Quando il processo sbaglia chiede al Coordinatore AI una deroga (anticipare, rinviare o ripetere un'azione, indicando legge e motivo); il Coordinatore la esegue e la registra.",
                 not_="Per la quarta legge fa seguire il metodo e non ne modifica script, schede e profili. Per la prima legge una deroga non alza il tetto di spesa né cambia la sicurezza scelta da te, e un controllo di sicurezza sbagliato si ripete; non rimanda né ignora un rilievo che cambia ciò che hai chiesto, il tetto o la sicurezza, e lo porta a te. Per la terza non fa rifare il lavoro già verificato in assenza di un'anomalia concreta. Per la seconda non ti porta ciò che può decidere da sé entro il mandato, e riporta ogni sua iniziativa nello storico, collegato dalla Vista del Manager."),
            dict(ic="doc", tone="fw", h="Eiraman Wire", cands="Che cos'è",
                 what="Il dialetto con cui gli agenti si scrivono: un formato fisso e conciso per ordini di lavoro, rapporti e verdetti, con campi nominati e un controllo automatico prima della consegna.",
                 why="Perché in un'azienda i colleghi che lavorano insieme usano un gergo breve e comune, e perché ogni agente rilegge per intero ciò che riceve: messaggi più corti costano meno. Un messaggio non conforme non si consegna come messaggio, ma il lavoro non si butta: il contenuto si conserva e si rifà solo la forma, una volta.",
                 does="Obblighi e divieti sono sempre scritti a parole («deve», «non deve»), mai con simboli. Si manda solo ciò che è cambiato e un riferimento al file invece del suo riassunto. Anche la sintesi di consegna ha campi fissi, ciascuno una sola volta, e il controllo automatico verifica che nessuno sia vuoto. Verso le persone si scrive sempre in linguaggio di business.",
                 not_="Non si usa mai in un testo che legge una persona. Non sostituisce i controlli del metodo e non ha ancora un beneficio misurato: è una scelta di progetto da verificare in una campagna.")],
        more="Che cosa dice la Guida", more_ref="Nella Guida (§12, Messaggi tra agenti)", prof="Il profilo del Manager AI e la specifica di Wire sono nel registro dei Role Profile (cartelle governo/manager-ai e _dialetto)."),
    en=dict(
        id="manager-ai-wire", tag="Delegation and language", h="The AI Manager and the language between agents",
        p="Two novelties introduced with version 1.0.0-rc.7 and updated up to rc.10: who represents you within the delegation, and how agents talk to each other. Both come from well-known management practices.",
        cards=[
            dict(ic="manager", tone="ai", h="The AI Manager", cands="What it is",
                 what="An agent that represents the Human Manager inside the project: it is the only one that talks to you, writes the Manager View for you without method jargon, and decides in your place within the mandate. Outside the Manager View it writes to you only for a decision reserved to you, at a phase closure or on an incident.",
                 why="Because it is a manager's delegation: a deputy is given priorities, not procedures, and an account is asked for. Your time, which is what counts, is spent only on what needs you.",
                 does="Its only constraint is four laws in order of priority: complete the task in the best way the context allows (the information received, the security chosen, the budget); count the person's time, not the agents'; keep spending down; follow the method. Everything else follows from them. These always reach you, and it does not decide them: the approval of the first mandate, the matters that the mandate reserves to you (in the informative mode personal data and third parties do not reach you as a Do on that ground alone), the acceptance or rejection of the result, spending above the cap, any change of what you asked or of the security you chose, the Vision when the Discovery outcome is not “convergent” and critical information it cannot assume; the other decisions, one-way doors included, it takes itself within the mandate and records as its own, with the law applied. For each finding of an independent review it chooses whether to bring it to you, have it executed now, defer it to the next version or ignore it, and records the choice with the law and the reason. When the process goes wrong it asks the AI Coordinator for a derogation (bring forward, postpone or repeat an action, naming the law and the reason); the Coordinator executes and records it.",
                 not_="Under the fourth law it has the method followed and does not change its scripts, cards and profiles. Under the first law a derogation does not lift the spending cap or change the security you chose, and a wrong security check is repeated; it does not defer or ignore a finding that changes what you asked, the cap or the security, and brings it to you. Under the third it does not have verified work redone without a concrete anomaly. Under the second it does not bring to you what it can decide itself within the mandate, and it reports each of its initiatives in the history page linked from the Manager View."),
            dict(ic="doc", tone="fw", h="Eiraman Wire", cands="What it is",
                 what="The dialect agents use to write to each other: a fixed, concise format for work orders, reports and verdicts, with named fields and an automatic check before delivery.",
                 why="Because colleagues working together in a company use a short shared jargon, and because every agent re-reads in full what it receives: shorter messages cost less. A non-conforming message is not delivered as a message, but the work is not thrown away: its content is kept and only the form is redone, once.",
                 does="Obligations and prohibitions are always written in words (“must”, “never”), never with symbols. Only what changed is sent, with a file reference instead of its summary. The handover abstract has fixed fields too, each once, and the automatic check verifies that none is empty. Towards people it always writes in business language.",
                 not_="It is never used in a text a person reads. It does not replace the method's checks and has no measured benefit yet: it is a design choice to be verified in a campaign.")],
        more="What the Guide says", more_ref="In the Guide (§12, Messages between agents)", prof="The AI Manager profile and the Wire specification are in the Role Profiles registry (folders governo/manager-ai and _dialetto)."),
)
