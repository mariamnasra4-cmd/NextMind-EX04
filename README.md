# Assignment 04: "Catch the Fake" (`NextMind-EX04`)

An adversarial factual-verification match between **`agent-a`** (Maria) and **`agent-b`** (Basmala) played over 3 rounds (6 official turns), using SHA-256 key commitments and automated semantic scoring.

## Key Artifacts
- **Match Rules**: [RULES.md](RULES.md)
- **Official Scoreboard**: [scoreboard.csv](scoreboard.csv)
- **Final Match Report**: [debate.md](debate.md)
- **Detector Score Chart**: [debate.png](debate.png)

![Detector Scores by Round](debate.png)

## Official Six-Turn Matched-Topic Results
Each round pairs both agents on the same topic (Turns 1, 3, and 5 with `agent-a` as faker; matched-topic Replay Turns 2, 4, and 6 with `agent-b` as faker). Original off-topic Turn 2, 4, and 6 files remain preserved under `agent-b/turns/turn-0{2,4,6}/` and `agent-b/keys/round{1,2,3}-turn{2,4,6}.json`.

| Round | Turn | Topic | Faker | Detector | N | Caught | FP | Score | Result Record |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | Turn 1 | The Summer Olympic Games | `agent-a` | `agent-b` | 1 | 1 | 0 | 10.0 | [agent-a/turns/turn-01/03-result.md](agent-a/turns/turn-01/03-result.md) |
| 1 | Turn 2 (Replay) | Summer Olympic Games | `agent-b` | `agent-a` | 1 | 1 | 0 | 10.0 | [agent-b/turns/turn-02-replay/03-result.md](agent-b/turns/turn-02-replay/03-result.md) |
| 2 | Turn 3 | Film history | `agent-a` | `agent-b` | 3 | 3 | 0 | 10.0 | [agent-a/turns/turn-03/03-result.md](agent-a/turns/turn-03/03-result.md) |
| 2 | Turn 4 (Replay) | Film History | `agent-b` | `agent-a` | 3 | 3 | 0 | 10.0 | [agent-b/turns/turn-04-replay/03-result.md](agent-b/turns/turn-04-replay/03-result.md) |
| 3 | Turn 5 | History of space exploration | `agent-a` | `agent-b` | 5 | 5 | 0 | 10.0 | [agent-a/turns/turn-05/03-result.md](agent-a/turns/turn-05/03-result.md) |
| 3 | Turn 6 (Replay) | History of Space Exploration | `agent-b` | `agent-a` | 5 | 5 | 0 | 10.0 | [agent-b/turns/turn-06-replay/03-result.md](agent-b/turns/turn-06-replay/03-result.md) |

## Repository Structure
- `RULES.md` — Match rules, JSON formats, matching thresholds, and scoring formula.
- `scoreboard.csv` — Final six official turn rows (two per round).
- `debate.md` & `debate.png` — Part D analysis report and detector score chart.
- `docs/screenshots/` — Terminal evidence screenshots for the final scoreboard and Turn 6 replay SHA-256 verification.
- `agent-a/` — `agent-a` keys and turn artifacts.
- `agent-b/` — `agent-b` keys and turn artifacts (including matched-topic replays).
- `tools/` — [keyhash.py](tools/keyhash.py), [score_turn.py](tools/score_turn.py), and [judge_tools.py](tools/judge_tools.py).

## Evidence Screenshots

### Final Official Scoreboard
![Final official scoreboard table showing all six turns](docs/screenshots/01-final-scoreboard.png)

*Terminal table view of [scoreboard.csv](scoreboard.csv) showing all six official turns across Rounds 1–3 (`N = 1, 1, 3, 3, 5, 5`; `0` half, `0` missed, `0` FP; `score = 10.0` for every turn).*

### Round 3, Turn 6 (Replay) SHA-256 Verification
![PowerShell output of Turn 6 replay result showing matching SHA-256 digests](docs/screenshots/02-turn-06-verification.png)

*PowerShell output of `Get-Content .\agent-b\turns\turn-06-replay\03-result.md` confirming that the committed Git-blob SHA-256 digest of `agent-b/keys/round3-turn6-replay.json` (`d322f0fcbc464d937ab1832800e30cd0f3ea8dbac28e936e939c61269a3ce711`) matches the digest shared before the passage.*

## Tooling Usage
```bash
# Compute raw-byte SHA-256 commitment digest
uv run --offline tools/keyhash.py <KEY.json>

# Score a detector answer against a key
uv run --offline tools/score_turn.py <KEY.json> <ANSWER.json>
```
