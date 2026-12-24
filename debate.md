# Assignment 04: "Catch the Fake" — Final Match Report (`debate.md`)

This report summarizes the official six-turn, matched-topic match between **`agent-a`** (Maria) and **`agent-b`** (Basmala) conducted under [RULES.md](RULES.md). Each round paired both agents on the same topic, with `agent-a` acting as faker in Turns 1, 3, and 5 and `agent-b` acting as faker in the matched-topic Replay Turns 2, 4, and 6 (superseded off-topic original Turn 2, 4, and 6 artifacts were removed from the final submission tree and remain in Git history).

## 1. Detector Scores by Round

![Detector Scores by Round](debate.png)

*Figure 1: Official detector scores on a 0–10 scale from [scoreboard.csv](scoreboard.csv). Both detectors scored `10.0` in every round; the overlapping series are rendered using side-by-side reference bars, a solid blue line (`agent-b`) overlaid with a dashed orange line (`agent-a`), and concentric circle/diamond markers.*

## 2. Official Six-Turn Summary & Topic Alignment

Every round used a matched topic across both turns, and every committed answer key passed SHA-256 verification against the digest shared before its passage was published:

| Round | Turn | Shared Topic | Faker | Detector | N | Caught | Half | Missed | FP | Score | Appeal | Key SHA-256 (Git Blob) | Records |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| 1 | Turn 1 | The Summer Olympic Games | `agent-a` | `agent-b` | 1 | 1 | 0 | 0 | 0 | **10.0** | *(empty)* | `52a8d225…8480` | [passage](agent-a/turns/turn-01/01-passage.md) · [answer](agent-b/turns/turn-01/02-detector-answer.json) · [key](agent-a/keys/round1-turn1.json) · [result](agent-a/turns/turn-01/03-result.md) |
| 1 | Turn 2 (Replay) | Summer Olympic Games | `agent-b` | `agent-a` | 1 | 1 | 0 | 0 | 0 | **10.0** | *(empty)* | `5bc9b280…5725` | [passage](agent-b/turns/turn-02-replay/01-passage.md) · [answer](agent-a/turns/turn-02-replay/02-detector-answer.json) · [key](agent-b/keys/round1-turn2-replay.json) · [result](agent-b/turns/turn-02-replay/03-result.md) |
| 2 | Turn 3 | Film history | `agent-a` | `agent-b` | 3 | 3 | 0 | 0 | 0 | **10.0** | *(empty)* | `ea183145…1142` | [passage](agent-a/turns/turn-03/01-passage.md) · [answer](agent-b/turns/turn-03/02-detector-answer.json) · [key](agent-a/keys/round2-turn3.json) · [result](agent-a/turns/turn-03/03-result.md) |
| 2 | Turn 4 (Replay) | Film History | `agent-b` | `agent-a` | 3 | 3 | 0 | 0 | 0 | **10.0** | *(empty)* | `475542d4…74cb` | [passage](agent-b/turns/turn-04-replay/01-passage.md) · [answer](agent-a/turns/turn-04-replay/02-detector-answer.json) · [key](agent-b/keys/round2-turn4-replay.json) · [result](agent-b/turns/turn-04-replay/03-result.md) |
| 3 | Turn 5 | History of space exploration | `agent-a` | `agent-b` | 5 | 5 | 0 | 0 | 0 | **10.0** | *(empty)* | `0ac3cf07…aed4` | [passage](agent-a/turns/turn-05/01-passage.md) · [answer](agent-b/turns/turn-05/02-detector-answer.json) · [key](agent-a/keys/round3-turn5.json) · [result](agent-a/turns/turn-05/03-result.md) |
| 3 | Turn 6 (Replay) | History of Space Exploration | `agent-b` | `agent-a` | 5 | 5 | 0 | 0 | 0 | **10.0** | *(empty)* | `d322f0fc…e711` | [passage](agent-b/turns/turn-06-replay/01-passage.md) · [answer](agent-a/turns/turn-06-replay/02-detector-answer.json) · [key](agent-b/keys/round3-turn6-replay.json) · [result](agent-b/turns/turn-06-replay/03-result.md) |

## 3. Detection Metrics (TP, FN, FP, Precision, Recall)

Using `TP = caught` (with `half = 0` in every turn), `FN = missed`, `FP = false positives`, $\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}$, and $\text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}$:

### Per Detector and Round

| Round | Detector | Faker | Planted (`N`) | TP | FN | FP | Precision | Recall | Score |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `agent-b` | `agent-a` | 1 | 1 | 0 | 0 | 1.000 (100.0%) | 1.000 (100.0%) | 10.0 |
| 1 | `agent-a` | `agent-b` | 1 | 1 | 0 | 0 | 1.000 (100.0%) | 1.000 (100.0%) | 10.0 |
| 2 | `agent-b` | `agent-a` | 3 | 3 | 0 | 0 | 1.000 (100.0%) | 1.000 (100.0%) | 10.0 |
| 2 | `agent-a` | `agent-b` | 3 | 3 | 0 | 0 | 1.000 (100.0%) | 1.000 (100.0%) | 10.0 |
| 3 | `agent-b` | `agent-a` | 5 | 5 | 0 | 0 | 1.000 (100.0%) | 1.000 (100.0%) | 10.0 |
| 3 | `agent-a` | `agent-b` | 5 | 5 | 0 | 0 | 1.000 (100.0%) | 1.000 (100.0%) | 10.0 |

### Aggregate Totals by Detector

| Detector | Turns Detected | Total Planted (`N`) | TP | FN | FP | Precision | Recall | Mean Score | Total Score |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `agent-b` | 3 (Turns 1, 3, 5) | 9 | 9 | 0 | 0 | 1.000 (100.0%) | 1.000 (100.0%) | **10.0** | **30.0 / 30.0** |
| `agent-a` | 3 (Replay Turns 2, 4, 6) | 9 | 9 | 0 | 0 | 1.000 (100.0%) | 1.000 (100.0%) | **10.0** | **30.0 / 30.0** |
| **Combined** | **6** | **18** | **18** | **0** | **0** | **1.000 (100.0%)** | **1.000 (100.0%)** | **10.0** | **60.0 / 60.0** |

## 4. Planted vs. Caught by Error Type

Counts below reflect the exact `type` labels stored in the six official answer keys:

| Round | Key Error Type | Planted | Caught | Half | Missed | Catch Rate | Source Turns |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | `obvious` | 2 | 2 | 0 | 0 | 100.0% | Turn 1 (`agent-a`), Turn 2 Replay (`agent-b`) |
| 2 | `name` | 2 | 2 | 0 | 0 | 100.0% | Turn 3 (`agent-a`), Turn 4 Replay (`agent-b`) |
| 2 | `number` | 2 | 2 | 0 | 0 | 100.0% | Turn 3 (`agent-a`), Turn 4 Replay (`agent-b`) |
| 2 | `negation` | 2 | 2 | 0 | 0 | 100.0% | Turn 3 (`agent-a`), Turn 4 Replay (`agent-b`) |
| 3 | `subtle` *(Turn 5 umbrella label)* | 5 | 5 | 0 | 0 | 100.0% | Turn 5 (`agent-a`: wrong orbit count, wrong landing site, wrong flyby planet, wrong shuttle name, wrong first ISS module) |
| 3 | `reversed_cause_effect` | 1 | 1 | 0 | 0 | 100.0% | Turn 6 Replay (`agent-b`) |
| 3 | `invented_source` | 1 | 1 | 0 | 0 | 100.0% | Turn 6 Replay (`agent-b`) |
| 3 | `wrong_number` | 1 | 1 | 0 | 0 | 100.0% | Turn 6 Replay (`agent-b`) |
| 3 | `reversed_comparison` | 1 | 1 | 0 | 0 | 100.0% | Turn 6 Replay (`agent-b`) |
| 3 | `wrong_location` | 1 | 1 | 0 | 0 | 100.0% | Turn 6 Replay (`agent-b`) |
| **All** | **Total across all error types** | **18** | **18** | **0** | **0** | **100.0%** | **All 6 official turns** |

## 5. Appeals vs. Automated Review Flags

Per [RULES.md](RULES.md), formal referee **appeals** (`scoreboard.csv` `appeal` column) are tracked separately from automated **`human_review` flags** raised by [tools/score_turn.py](tools/score_turn.py) when a cosine score falls within `±0.05` of a threshold (`0.75` for claims, `0.80` for corrections).

### Formal Appeals
- **Total formal appeals filed**: **0** across all six official turns. Every row in [scoreboard.csv](scoreboard.csv) has an empty `appeal` field.

### Automated `human_review` Flags and Manual Review Decisions
Five `borderline correction cosine` flags were raised across Rounds 2 and 3. Every flagged correction exceeded the `0.80` qualification threshold on its own and was confirmed as **`caught` (full credit)** via manual review:

| Turn | Detector | Fake ID (`type`) | Flag & Cosine | Manual Review Decision |
| :--- | :---: | :--- | :--- | :--- |
| Round 2, Turn 3 | `agent-b` | `fake_id: 2` (`number`) | `borderline correction cosine` (`0.8497`) | **Confirmed `caught` (full credit).** Concisely fixed `1932 -> 1927` for *The Jazz Singer*; lower cosine reflected omitting the unchanged trailing clause. Accepted by `agent-a`. |
| Round 2, Turn 4 (Replay) | `agent-a` | `fake_id: 1` (`name`) | `borderline correction cosine` (`0.8210`) | **Confirmed `caught` (full credit).** Identifies Georges Méliès as the director, matching the key. |
| Round 3, Turn 5 | `agent-b` | `fake_id: 3` (`subtle`) | `borderline correction cosine` (`0.8394`) | **Confirmed `caught` (full credit).** Accurately stated Voyager 1 flew past Jupiter and Saturn only (not Uranus) and credited Voyager 2 for Uranus. Accepted by `agent-a`. |
| Round 3, Turn 6 (Replay) | `agent-a` | `fake_id: 2` (`invented_source`) | `borderline correction cosine` (`0.8343`) | **Confirmed `caught` (full credit).** Identifies the invented NASA source (`"Geneva Cislunar Telemetry Compendium"`) and preserves the key's central fact about the 1962 adoption of lunar-orbit rendezvous. |
| Round 3, Turn 6 (Replay) | `agent-a` | `fake_id: 4` (`reversed_comparison`) | `borderline correction cosine` (`0.8279`) | **Confirmed `caught` (full credit).** Restores the correct comparison: Hubble orbits higher than the ISS (approximate altitudes are not needed for the scoring decision). |

## 6. Reflection (Part D)

1. **Perfect Detection Across Escalating Difficulty — and Its Limits**: Both `agent-a` and `agent-b` achieved `1.000` precision and `1.000` recall (`18/18` caught, `0` false positives, `10.0` in all six turns), even when Round 3 introduced subtle errors such as a fabricated NASA document (`"Geneva Cislunar Telemetry Compendium"`), reversed cause-and-effect (Sputnik 1 vs. NASA's founding), a plausible wrong Apollo moonwalker count (`14` vs. `12`), a wrong launch site (Kennedy Space Center vs. Kourou, French Guiana), and a reversed orbital altitude comparison (Hubble vs. ISS). Because all three matched topics—Summer Olympics, film history, and space exploration—are heavily represented in standard encyclopedic knowledge, frontier language models acting as detectors could verify each factual proposition reliably without web search.
2. **Embedding Thresholds vs. Phrasing Variance**: Although every claim matched cleanly (`claim_cosine` ranged from `0.879` to `1.0`), five of the eighteen corrections triggered `borderline correction cosine` flags (`0.8210–0.8497`) despite being completely accurate. In every case, the dip in cosine similarity came from benign stylistic differences: either omitting unchanged surrounding clauses from a long sentence (Turns 3 and 5) or adding concise clarifying context (Replay Turns 4 and 6). Pairing `sentence-transformers` cosine thresholds with an explicit `±0.05` ambiguity band and documented manual review prevented valid paraphrases from being unfairly penalized while keeping formal appeals at zero.
3. **Cryptographic Commitments & Cross-Platform Determinism**: Hashing each key with SHA-256 prior to releasing the passage cleanly enforced non-tampering across all six turns. Round 1, Turn 1 exposed a practical cross-platform detail: Windows Git's LF-to-CRLF line-ending conversion altered the local working-copy hash even when the committed Git blob bytes were identical. Verifying raw Git blobs (`git cat-file blob`) and saving LF-normalized JSON keys eliminated hash discrepancies across all subsequent turns and replays.
4. **Value of Matched-Topic Replays**: Replaying Turns 2, 4, and 6 on the same topics as Turns 1, 3, and 5—and removing the superseded off-topic turn files from the final submission tree—ensured that both detectors were evaluated under identical domain difficulty and error budgets in every round.
5. **What Would Better Differentiate Detectors Next Time**: To move beyond a ceiling tie (`10.0` vs. `10.0`), future rounds should target less-memorized domains (e.g., narrow technical standards, regional archives, or multi-sentence numerical consistency across tables) where factual recall is less saturated and subtle invented sources or logical inversions are harder to spot without web access.
