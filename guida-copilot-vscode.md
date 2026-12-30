# Appunti su GitHub Copilot in Visual Studio Code

Guida rapida di riferimento per orientarsi tra modalità operative, modelli AI, file di personalizzazione e flussi di lavoro.

---

## 1. La metafora di base: come funziona l'ecosistema

Per non perdersi tra le varie opzioni dell'interfaccia, conviene distinguere quattro livelli indipendenti:

* **Modello AI (il "motore"):** È l'intelligenza artificiale scelta nel menu in basso nella chat (es. *GPT-6.1 Terra*, *Claude Sonnet 5.5*, *MAI Code 2*). Determina capacità di ragionamento, velocità e consumo dei crediti mensili (*Premium Requests*).
* **Agent / Modalità (la "centralina"):** Definisce *cosa* il modello può fare fisicamente nel workspace (solo leggere, proporre modifiche mirate o agire autonomamente) e quali **Tools** (strumenti) ha a disposizione.
* **`.github/copilot-instructions.md` (il "codice della strada"):** Regole permanenti del progetto valide sempre, indipendentemente dal modello o dall'agente selezionato.
* **Contesto (`#file`, `#selection`, `@workspace`, storico chat):** È il "carburante" fornito ad ogni turno. I modelli sono *stateless* (senza memoria propria): è VS Code a conservare lo storico della chat e a inviarlo al modello attivo ad ogni nuovo messaggio.

---

## 2. Le modalità della Chat (Menu in basso a sinistra)

| Modalità / Voce | Comportamento | Quando usarla |
| :--- | :--- | :--- |
| **Ask** | **Sola lettura.** Risponde a domande e analizza il codice senza toccare alcun file. | Chiarimenti sulla sintassi, spiegazioni di blocchi di codice, audit architetturali prima di intervenire. |
| **Edit** | **Modifica controllata.** Propone *diff* da accettare/rifiutare solo sui file indicati esplicitamente. | Interventi chirurgici su 1 o 2 file già noti. |
| **Agent** | **Operatività autonoma.** Esplora il progetto, legge/modifica file ed esegue comandi (chiedendo conferma) in loop fino all'obiettivo. | Refactoring multi-file, implementazione di nuovi moduli, debugging strutturale. |
| **Custom Agent** (es. `agent1`) | Profilo definito in `.github/agents/*.agent.md` con prompt e permessi specifici. | Solo quando serve un ruolo dedicato o un blocco di sicurezza (es. revisore in sola lettura senza tool di scrittura). |

> **Nota sul cambio in corsa:** Passare da una modalità all'altra (es. da *Ask* ad *Agent*) o cambiare modello AI **non interrompe la chat**: tutta la cronologia resta visibile al nuovo modello/agente.

---

## 3. Gestione del Contesto (`#` e `@`)

Copilot non legge automaticamente l'intero disco ad ogni domanda per limiti di finestra di contesto e costi. I prefissi nella chat servono a guidarlo in modo mirato:

* **`#file` / `#folder`:** Allega uno specifico file o cartella al prompt.
* **`#selection`:** Passa esattamente le righe evidenziate nell'editor.
* **`#terminalLastCommand`:** Invia l'ultimo comando eseguito nel terminale e il relativo output/errore.
* **`@workspace`:** Fa cercare e indicizzare i file rilevanti dell'intero progetto (molto utile in modalità *Ask*).

*(Suggerimento: espandendo la voce **"References"** / **"Used X references"** in cima alle risposte della chat si può verificare quali file ha effettivamente letto).*

---

## 4. I file di personalizzazione del progetto (`.github/`)

### A. `.github/copilot-instructions.md` (Il file più importante)
Viene caricato **automaticamente** in ogni sessione di chat. È il posto giusto per scrivere le regole generali del progetto:
* Architettura e separazione tra moduli.
* Vincoli di stile (es. *"fai modifiche chirurgiche e poco invasive"*).
* Regole sui commenti (es. *"commenta il codice aggiunto o modificato spiegando il perché funzionale dell'intervento"*).
* Divieti (es. *"non generare riassunti nei file `.md` se non richiesto esplicitamente"*).

### B. `.github/agents/<nome>.agent.md` (Agenti personalizzati)
Un file `.agent.md` è diviso in due parti nettamente distinte:
1. **Intestazione YAML (tra `---` e `---`):** Metadati rigidi letti dal parser di VS Code. **Non scrivere frasi discorsive qui dentro.**
2. **Corpo Markdown (sotto il secondo `---`):** Il *system prompt* in linguaggio naturale letto dall'AI.

```markdown
---
name: agent1
description: Breve descrizione del ruolo dell'agente
tools: ['*']
---

Istruzioni discorsive per l'agente (es. ispeziona sempre i file con i tool prima di rispondere).
```

Attenzione ai tools: Se la riga tools: manca, è vuota o contiene testo non valido, l'agente perde l'accesso ai file del workspace e chiede di fare copia-incolla in chat. Con tools: ['*'] eredita tutti gli strumenti attivi.

Pannello di controllo: Da Command Palette (Ctrl+Shift+P) -> Chat: Open Customizations (scheda Tools) si visualizzano tutti gli strumenti integrati e MCP disponibili.

## 5. Strategia costi / risultati (Scelta del modello)
In modalità Agent, una singola richiesta genera più chiamate interne consecutive: usare sempre modelli di punta consuma rapidamente i crediti mensili. Conviene alternare i modelli anche nella stessa chat:

Analisi, audit e pianificazione: Modelli ad alto ragionamento (es. GPT-6.1 Terra con effort Medium/High o Claude Sonnet 5.5).

Esecuzione di un piano già definito: Copilot Fusion (applicherà automaticamente lo sconto usando modelli misti) oppure Claude Sonnet 5.5.

Domande didattiche, spiegazioni di codice, piccoli ritocchi o commenti: Modelli veloci/scontati (es. MAI Code 2 50% off, Claude Haiku 5.5, Gemini 4 Hydrogen).

## 6. Workflow consigliato su un progetto esistente
Prepara .github/copilot-instructions.md con le regole di uniformità, commenti e stile minimalista.

Analisi in modalità Ask: Usa @workspace (o #file) con un modello capiente per diagnosticare criticità di robustezza, gestione eccezioni, concorrenza e uniformità senza modificare il codice.

Intervento in modalità Agent (un passo alla volta): Passa ad Agent nella stessa chat e chiedi di applicare un singolo punto per volta su file specifici.

Controllo prima della conferma: Tieni attivo Manual permissions in basso a sinistra nella chat (e fai commit Git frequenti) per ispezionare sempre i diff proposti prima di consolidarli.

## 7. Checklist rapida se qualcosa non torna
- Copilot non legge i file e chiede copia-incolla: Verifica di non essere in modalità Ask senza @workspace/#file, oppure controlla che nell'intestazione YAML del custom agent sia presente tools: ['*'].

- Workspace in sola lettura: Controlla l'angolo in basso a sinistra di VS Code che non compaia Restricted Mode (Workspace Trust non attivo).

- Modifiche fatte a .agent.md non recepite: In una chat già aperta, commuta brevemente su Agent e poi torna sul tuo agente custom per forzare il ricaricamento del file.