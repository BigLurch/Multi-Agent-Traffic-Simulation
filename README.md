# Multi-Agent Traffic Simulation

## Overview

Detta projekt är en enkel simulering av ett trafiksystem byggt med en multi-agent-arkitektur i Python.
Systemet simulerar trafik i ett 2x2 grid av korsningar där varje korsning styrs av en egen agent.

Simuleringen körs i diskreta tidssteg och kräver ingen användarinput – all trafik genereras internt i systemet.

---

## Syfte

Målet med projektet är att demonstrera:

* Multi-agent system design
* Separation of concerns
* Perceive–Decide–Act-loop
* Orchestrator pattern
* Spårbarhet och loggning
* COSTAR-strukturerade prompts

---

## Systemarkitektur

Systemet består av tre huvudkomponenter:

### 1. TrafficEnvironment (Orchestrator)

* Ansvarar för att köra simuleringen
* Genererar observationer
* Koordinerar alla agenter
* Applicerar actions
* Loggar systemets tillstånd

### 2. IntersectionAgent (Specialist Agents)

* En agent per korsning
* Fattar beslut om trafikljus (NS eller EW)
* Följer en perceive-decide-act-loop

### 3. MetricsCollector (Metrics Agent)

* Samlar statistik från varje steg
* Beräknar t.ex. kölängd och throughput
* Skapar en sammanfattning efter simuleringen

---

## Hur systemet fungerar

Simuleringen körs i en loop:

1. Environment genererar trafik (kölängder)
2. Observationer skickas till varje agent
3. Varje agent:

   * observerar tillståndet
   * bygger intern state
   * fattar beslut (NS/EW)
4. Actions skickas tillbaka till environment
5. Environment uppdaterar systemet
6. Metrics samlas in
7. Nästa tidssteg körs

Detta sker utan extern input – systemet är helt autonomt.

---

## Agentdesign

Varje IntersectionAgent följer denna loop:

* **Observe**: Tar emot kölängder och current phase
* **State**: Beräknar belastning (NS vs EW)
* **Decide**: Väljer fas baserat på belastning
* **Act**: Returnerar vald fas

---

## Prompt-struktur (COSTAR)

Varje agent använder en systemprompt strukturerad enligt COSTAR:

* Context
* Objective
* Style
* Tone
* Audience
* Response

Prompterna är separerade i:

```
prompts/system_prompts.py
```

Detta gör systemet:

* modulärt
* tydligt
* lätt att underhålla

---

## Output

Simuleringen skriver ut:

* tillstånd per steg (sista 5 steg visas)
* kölängder per korsning
* valda trafikfaser
* total köbelastning

### Exempel:

```
--- Step 48 ---
ID   | Phase | Action | NS | EW | Queues
--------------------------------------------------
I00  | NS    | NS     | 0  | 0  | N=0 S=0 E=0 W=0
I01  | EW    | EW     | 1  | 1  | N=0 S=1 E=0 W=1
...
Total queue: 7
```

---

## Simulation Summary

Efter körning:

* antal steg
* total kölängd
* antal passerade fordon
* genomsnittlig belastning

---

## 🛠️ Hur man kör

```bash
python main.py
```

---

## Projektstruktur

```
uppgift_5/
├── core/
├── agents/
├── metrics/
├── scenarios/
├── prompts/
├── logs/
├── main.py
├── config.py
```

---

## Designval

* Förenklad modell (kölängder istället för individuella bilar)
* Ingen GUI (fokus på logik)
* Lokal agent-beslutsfattning
* Deterministisk struktur + enkel stochastic trafik

---

## Säkerhet & Robusthet

* Separation av ansvar mellan agenter
* Tydlig kontroll via orchestrator
* Loggning av beslut (spårbarhet)
* Begränsad agent-behörighet

---

## Sammanfattning

Systemet visar hur ett multi-agent-system kan användas för att simulera trafikflöden på ett strukturerat och spårbart sätt.
Genom att dela upp ansvar mellan olika agenter blir systemet mer modulärt, testbart och realistiskt.

---
# Multi-Agent-Traffic-Simulation
