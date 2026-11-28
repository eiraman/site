# SPDX-FileCopyrightText: 2026 Paolo Ungari and contributors
# SPDX-License-Identifier: Apache-2.0
"""Releases of the Eiraman method: the single source of the "Versions" page and of the note on the home page (CR-041).

Everything the site says about releases comes from this file. Before publication (a Do of the Human Manager) set
RC7_DATE and the version numbers marked "to be set" to the published ones, then regenerate: both languages follow.
"""
import datetime

RC7_DATE = "2026-11-28"   # planned date of the publication (CR-041); the publisher corrects it if the Do falls on another day. The single constant of the latest release date.
LATEST_GUIDE = "1.0.0-rc.7"

# Versions of the artefacts in each release. For rc.7 the numbers are those of the frozen local candidates
# (CR-041, 28 November 2026) and are to be set at publication.
ARTEFACTS = {
    "rc.7": [  # (key, version, state)
        ("guide", "1.0.0-rc.7", "candidate"), ("guide_it", "1.0.0-rc.7+it.1", "candidate"),
        ("registry", "0.12.0", "candidate"), ("coordinator", "0.21.6", "candidate"), ("manager_ai", "0.5.3", "candidate"),
        ("seniority", "0.5.2", "candidate"), ("wire", "0.5.2", "candidate"), ("tools", "0.6.2", "candidate"), ("framework", "0.4.0", "candidate"),
        ("site", "0.12.0", "candidate"), ("kit", "0.11.0", "candidate"),
    ],
    "rc.6": [("guide", "1.0.0-rc.6", ""), ("guide_it", "1.0.0-rc.6+it.1", ""), ("registry", "0.11.0", ""),
             ("coordinator", "0.13.0", ""), ("tools", "0.5.0", ""), ("framework", "0.3.0", ""),
             ("site", "0.11.0", ""), ("kit", "0.10.0", "")],
}

ART_LABEL = {
    "it": dict(guide="Guida (inglese, testo di riferimento)", guide_it="Guida, traduzione italiana", registry="Registro dei Role Profile",
               coordinator="Coordinatore AI", manager_ai="Manager AI", seniority="Mappa della Seniority Digitale", wire="Eiraman Wire", tools="Strumenti (Tools)",
               framework="Framework esteso", site="Sito", kit="Kit"),
    "en": dict(guide="Guide (English, reference text)", guide_it="Guide, Italian translation", registry="Role Profiles registry",
               coordinator="AI Coordinator", manager_ai="AI Manager", seniority="Digital Seniority map", wire="Eiraman Wire", tools="Tools",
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
    dict(id="rc.7", guide="1.0.0-rc.7", date=RC7_DATE, state="candidate",
         intro=dict(it="Settima release candidate della Guida, con i cambiamenti dal 27 novembre in poi. Non è ancora in vigore e non è misurata.",
                    en="Seventh release candidate of the Guide, with the changes made from 27 November onwards. It is not yet in force and it is not measured."),
         news=dict(
             it=[("Una piramide di competenza digitale",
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
             en=[("A pyramid of digital seniority",
                  "Work goes, as far as possible, to smaller and cheaper models; the most capable models are kept for what needs them, and whoever checks works one level above whoever executes. A level rises only for a recorded cause. The reasoning effort is also set by level: less reasoning where work runs in review cycles."),
                 ("The AI Manager",
                  "It represents the Human Manager within the delegation and its only constraint is four laws in order of priority. It decides within the mandate, one-way doors included; it brings to the person spending above the cap, changes of what was asked or of the security chosen, and a Vision without a «convergent» outcome. It replaces the Interpreter, which was never released."),
                 ("Eiraman Wire",
                  "A fixed, concise dialect that agents use to write to each other, to cut what every agent re-reads and so the cost. Obligations and prohibitions are always written in words; what a person reads stays in business language."),
                 ("Proportional and iterative Discovery and Design",
                  "The number of roles and rounds follows the size of the project and may go below the five Discovery roles (a declared exception, to which the kit will be aligned); each iteration is small and at its end the AI Manager decides whether more is needed. The Discovery judge assesses substance (do we know enough to build what was asked?) and has three outcomes: convergent, convergent with reservations, not convergent. The AI Manager decides the Vision when the outcome is «convergent»; otherwise it goes to the Human Manager."),
                 ("Design covers administration and data; the proof of concept is real",
                  "If the product handles data about people, the Design includes the administration and data-management functions, with acceptance criteria the user can check and that become the tests. The proof of concept is a minimal script that is run, never only written on paper."),
                 ("The Manager's View fixed",
                  "Cost estimate, phase, acceptance and publication always shown, method terms explained, a tree of phases, tasks and teams.")]),
         honest=dict(
             it=["Non misurata: nessuna campagna di misura del metodo è stata completata (Guida, §15).",
                 "Le novità sulla Scoperta e sul Design sono cambiamenti del metodo, non risultati: non sono ancora provate in un pilota reale.",
                 "Un primo confronto informale, in una sola esecuzione, suggerisce che la coppia senza metodo (la baseline semplice) possa ottenere un risultato simile a un costo molto più basso. Non è una campagna e non prova nulla da sola: sarà una campagna di misura a dirlo."],
             en=["Not measured: no measurement campaign of the method has been completed (Guide, §15).",
                 "The news on Discovery and Design are changes to the method, not results: they have not yet been tried in a real pilot.",
                 "A first informal comparison, in a single run, suggests that the simple baseline (the pair without the method) can reach a similar result at a much lower cost. It is not a campaign and proves nothing by itself: a measurement campaign will tell."])),
    dict(id="rc.6", guide="1.0.0-rc.6", date="2026-11-27", state="",
         intro=dict(it="Sesta release candidate. Non misurata.", en="Sixth release candidate. Not measured."),
         news=dict(
             it=[("Il ruolo manageriale si estende alla sicurezza",
                  "Chi delega sa che cosa il compito comporta per sicurezza, privacy e conformità, tramite la classificazione e il Security Officer."),
                 ("Il metodo si applica a se stesso e si misura",
                  "Ogni regola è un'ipotesi da misurare contro una baseline, cioè gli stessi compiti senza il metodo; chi mantiene il metodo ha l'obbligo di misurarlo."),
                 ("Traduzione italiana", "Traduzione italiana curata della Guida, con il testo inglese che resta quello di riferimento.")],
             en=[("The managerial role extends to security",
                  "Whoever delegates knows what the task implies for security, privacy and compliance, through the classification and the Security Officer."),
                 ("The method applies to itself and is measured",
                  "Each rule is a hypothesis measured against a baseline, the same tasks without the method; those who maintain the method must measure it."),
                 ("Italian translation", "A curated Italian translation of the Guide; the English text remains the reference.")]),
         honest=dict(it=["Non misurata."], en=["Not measured."])),
    dict(id="rc.5", guide="1.0.0-rc.5", date="2026-11-27", state="",
         intro=dict(it="Quinta release candidate.", en="Fifth release candidate."),
         news=dict(
             it=[("Due modi di classificazione: informativo e bloccante",
                  "Per l'uso personale la classificazione informa e registra, e la persona risponde di procedere; in lavoro e organizzazione, nel dubbio, blocca. L'organizzazione può imporre il modo bloccante.")],
             en=[("Two classification modes: informative and blocking",
                  "For personal use the classification informs and records, and the person answers for proceeding; in work and organisational contexts, in doubt, it blocks. An organisation may impose the blocking mode.")]),
         honest=dict(it=[], en=[])),
    dict(id="rc.1-rc.4", guide="1.0.0-rc.1 – 1.0.0-rc.4", date="2026-11-26", state="",
         intro=dict(it="Prime quattro release candidate, tutte il 26 novembre.", en="First four release candidates, all on 26 November."),
         news=dict(
             it=[("Dalla specifica 0.3 alla Guida", "Il metodo passa dalla specifica 0.3 alla Guida, con una revisione critica e le prime correzioni."),
                 ("Esecuzione sopra il livello qualificato", "Con una decisione registrata del Manager umano, un progetto di classe 1 può girare in un'adozione qualificata al livello 0.")],
             en=[("From specification 0.3 to the Guide", "The method moves from specification 0.3 to the Guide, with a critical review and the first corrections."),
                 ("Running above the qualified level", "By a recorded decision of the Human Manager, a class 1 project may run in an adoption qualified at level 0.")]),
         honest=dict(it=[], en=[])),
]

HOME_NOTE = dict(
    it=dict(pre="Ultima versione", body="Guida {v} · {d}", more="Le novità", cand="release candidate"),
    en=dict(pre="Latest version", body="Guide {v} · {d}", more="What is new", cand="release candidate"),
)

PAGE = dict(
    it=dict(title="Versioni · Eiraman", desc="Le versioni del metodo Eiraman, dalla più recente: che cosa è cambiato, in parole semplici, e che cosa non è stato misurato.",
            h1="Le versioni del metodo", why="Un metodo che governa il lavoro dell'AI deve dire che cosa cambia da una versione all'altra e che cosa è stato provato.",
            how_h="Come leggerle", how="Ogni versione indica la data e le novità principali, scritte per chi gestisce il lavoro e non per chi lo programma. Le versioni sono release candidate: non sono ancora in vigore e non sono misurate. Il registro completo, riga per riga, è nel CHANGELOG di ogni repository.",
            what_h="Le versioni", news="Le novità", honest="Che cosa non è dimostrato", arte="Versioni dei componenti",
            cand="release candidate", date_note="La data della release candidate più recente sarà confermata alla pubblicazione.", full="CHANGELOG della Guida", crumb="Versioni"),
    en=dict(title="Versions · Eiraman", desc="The versions of the Eiraman method, newest first: what changed, in plain words, and what has not been measured.",
            h1="Versions of the method", why="A method that governs the work of AI must say what changes from one version to the next and what has been proved.",
            how_h="How to read them", how="Each version gives its date and the main news, written for those who manage the work, not for those who program it. The versions are release candidates: they are not yet in force and not measured. The complete record, line by line, is in the CHANGELOG of each repository.",
            what_h="The versions", news="What is new", honest="What is not demonstrated", arte="Versions of the components",
            cand="release candidate", date_note="The date of the latest release candidate will be confirmed at publication.", full="Guide CHANGELOG", crumb="Versions"),
)
CHANGELOG_URL = "https://github.com/eiraman/guide/blob/main/CHANGELOG.md"

# AI Manager and Eiraman Wire on the method page (CR-041, "Dai spazio al manager AI e Wire nei metodi").
# Source: Role Profile governo/manager-ai 0.5.3 and _dialetto/WIRE.md 0.5.2 of the registry 0.12.0. Vendor-neutral; no measured benefit is claimed.
MGRWIRE = dict(
    it=dict(
        id="manager-ai-wire", tag="Delega e linguaggio", h="Il Manager AI e il linguaggio tra gli agenti",
        p="Due novità di questa versione: chi ti rappresenta nella delega e come gli agenti si parlano tra loro. Entrambe vengono da pratiche di management note.",
        cards=[
            dict(ic="manager", tone="ai", h="Il Manager AI", cands="Che cos'è",
                 what="Un agente che rappresenta il Manager umano dentro il progetto: è l'unico a parlare con te, scrive per te la Vista del Manager senza parole del metodo e decide in tua vece entro il mandato.",
                 why="Perché è la delega di un manager: a un vice si danno priorità e non procedure, e si chiede il rendiconto. Così il tuo tempo, che è quello che conta, viene speso solo su ciò che richiede te.",
                 does="Il suo unico vincolo sono quattro leggi in ordine di priorità: completare il compito nel miglior modo che il contesto consente (le informazioni ricevute, la sicurezza scelta, il budget); contare il tempo della persona e non quello degli agenti; contenere la spesa; seguire il metodo. Tutto il resto ne discende. Per la prima legge porta a te la spesa oltre il tetto, ogni cambio di ciò che hai chiesto o della sicurezza scelta e la Visione quando l'esito della Scoperta non è «convergente»; le altre decisioni, anche le porte a una via, le prende lui entro il mandato e le registra come sue, con la legge applicata. Quando il processo sbaglia chiede al Coordinatore AI una deroga (anticipare, rinviare o ripetere un'azione, indicando legge e motivo); il Coordinatore la esegue e la registra.",
                 not_="Per la quarta legge fa seguire il metodo e non ne modifica script, schede e profili. Per la prima legge una deroga non alza il tetto di spesa né cambia la sicurezza scelta da te, e un controllo di sicurezza sbagliato si ripete. Per la terza non fa rifare il lavoro già verificato in assenza di un'anomalia concreta. Per la seconda non ti porta ciò che può decidere da sé entro il mandato, e riporta ogni sua iniziativa nella Vista del Manager."),
            dict(ic="doc", tone="fw", h="Eiraman Wire", cands="Che cos'è",
                 what="Il dialetto con cui gli agenti si scrivono: un formato fisso e conciso per ordini di lavoro, rapporti e verdetti, con campi nominati e un controllo automatico prima della consegna.",
                 why="Perché in un'azienda i colleghi che lavorano insieme usano un gergo breve e comune, e perché ogni agente rilegge per intero ciò che riceve: messaggi più corti costano meno. Un messaggio non conforme viene respinto.",
                 does="Obblighi e divieti sono sempre scritti a parole («deve», «non deve»), mai con simboli. Si manda solo ciò che è cambiato e un riferimento al file invece del suo riassunto. Verso le persone si scrive sempre in linguaggio di business.",
                 not_="Non si usa mai in un testo che legge una persona. Non sostituisce i controlli del metodo e non ha ancora un beneficio misurato: è una scelta di progetto da verificare in una campagna.")],
        more="Che cosa dice la Guida", more_ref="Nella Guida (§12, Messaggi tra agenti)", prof="Il profilo del Manager AI e la specifica di Wire sono nel registro dei Role Profile (cartelle governo/manager-ai e _dialetto)."),
    en=dict(
        id="manager-ai-wire", tag="Delegation and language", h="The AI Manager and the language between agents",
        p="Two novelties of this version: who represents you within the delegation, and how agents talk to each other. Both come from well-known management practices.",
        cards=[
            dict(ic="manager", tone="ai", h="The AI Manager", cands="What it is",
                 what="An agent that represents the Human Manager inside the project: it is the only one that talks to you, writes the Manager's View for you without method jargon, and decides in your place within the mandate.",
                 why="Because it is a manager's delegation: a deputy is given priorities, not procedures, and an account is asked for. Your time, which is what counts, is spent only on what needs you.",
                 does="Its only constraint is four laws in order of priority: complete the task in the best way the context allows (the information received, the security chosen, the budget); count the person's time, not the agents'; keep spending down; follow the method. Everything else follows from them. Under the first law it brings to you spending above the cap, any change of what you asked or of the security you chose, and the Vision when the Discovery outcome is not «convergent»; the other decisions, one-way doors included, it takes itself within the mandate and records as its own, with the law applied. When the process goes wrong it asks the AI Coordinator for a derogation (bring forward, postpone or repeat an action, naming the law and the reason); the Coordinator executes and records it.",
                 not_="Under the fourth law it has the method followed and does not change its scripts, cards and profiles. Under the first law a derogation does not lift the spending cap or change the security you chose, and a wrong security check is repeated. Under the third it does not have verified work redone without a concrete anomaly. Under the second it does not bring to you what it can decide itself within the mandate, and it reports each of its initiatives in the Manager's View."),
            dict(ic="doc", tone="fw", h="Eiraman Wire", cands="What it is",
                 what="The dialect agents use to write to each other: a fixed, concise format for work orders, reports and verdicts, with named fields and an automatic check before delivery.",
                 why="Because colleagues working together in a company use a short shared jargon, and because every agent re-reads in full what it receives: shorter messages cost less. A non-conforming message is rejected.",
                 does="Obligations and prohibitions are always written in words (“must”, “never”), never with symbols. Only what changed is sent, with a file reference instead of its summary. Towards people it always writes in business language.",
                 not_="It is never used in a text a person reads. It does not replace the method's checks and has no measured benefit yet: it is a design choice to be verified in a campaign.")],
        more="What the Guide says", more_ref="In the Guide (§12, Messages between agents)", prof="The AI Manager profile and the Wire specification are in the Role Profiles registry (folders governo/manager-ai and _dialetto)."),
)
