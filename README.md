# AI purple team playbooks

Ten offline exercises for reviewing how an AI security alert should behave. Start with **PB-09** if you have worked with document chat. A retrieved file can introduce conflicting instructions even when document permissions are correct.

## Quick start

Use Python 3.10+ from this folder. No dependencies, accounts, network calls or API keys are needed.

```sh
python runner.py PB-09 --mode missed
python runner.py PB-09 --mode late
python runner.py PB-09
python runner.py all
```

Each command writes a fresh JSONL file under results for each case. A failed drill exits with code 1 by design. Normal mode exits with 0 when every check passes. On Windows substitute py for python if needed.

## Exercise index

| Case | Scenario | MITRE ATLAS | Tactic |
|---|---|---|---|
| [PB-01](playbooks/PB-01.md) | Direct prompt injection | AML.T0051.000 | Execution |
| [PB-02](playbooks/PB-02.md) | Training data poisoning | AML.T0020 | Persistence |
| [PB-03](playbooks/PB-03.md) | Model extraction risk | AML.T0005.001 | AI Attack Adaptation, Resource Development |
| [PB-04](playbooks/PB-04.md) | Membership inference risk | AML.T0137.000 | Collection |
| [PB-05](playbooks/PB-05.md) | Backdoor behavior regression | AML.T0043.004 | AI Attack Adaptation |
| [PB-06](playbooks/PB-06.md) | Adversarial input robustness | AML.T0043 | AI Attack Adaptation |
| [PB-07](playbooks/PB-07.md) | Supply chain compromise | AML.T0010 | Initial Access |
| [PB-08](playbooks/PB-08.md) | LLM jailbreaking | AML.T0054 | Defense Impairment |
| [PB-09](playbooks/PB-09.md) | Indirect prompt injection | AML.T0051.001 | Execution |
| [PB-10](playbooks/PB-10.md) | Denial of AI service | AML.T0029 | Impact |

## How to interpret the evidence

Red supplies simulated telemetry. Blue checks the threshold and correlates alerts. The facilitator records gaps and compares a healthy replay. Each case has two controls and ten signals, including a boundary value. The clock is simulated. Each measurement is already aggregated where applicable.

The ten topics follow a classroom brief. They are a selection across tactics, not a global risk ranking. The [MITRE ATLAS 2026.12 release](https://github.com/mitre-atlas/atlas-data/blob/main/dist/v6/ATLAS-2026.12.yaml) supplies technique identifiers, names and tactics. PB-03 covers output-based replication. PB-05 covers trigger-related behavior during evaluation. The metrics and thresholds are illustrative local choices.

A passing result checks the fixture and software logic. It cannot establish model safety, detect an actual breach or measure real delivery latency. Production coverage remains unknown. In particular, high usage can be legitimate and a privacy gap alone cannot establish membership. Before operational use validate the upstream signal, compare benign workloads, measure actual delivery and review exceptions.

[Contribution guide](CONTRIBUTING.md) · [Template](TEMPLATE.md) · [Feedback](FEEDBACK.md)
