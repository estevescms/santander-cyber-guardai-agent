# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto desenvolvido para o desafio final do Bootcamp **Santander - Cibersegurança do Zero a Prática** (DIO), especializando o repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent) em um mentor de **AppSec e Cibersegurança Defensiva**.

---

## 🎯 Especialização Criada

Em vez de apenas responder diretamente, o **GuardAI** segue um fluxo profissional de segurança:
1. **Entende o contexto antes de agir** (ambiente, exposição, objetivo);
2. **Avalia e padroniza o risco** por **Impacto**, **Probabilidade** e **Severidade**;
3. **Conecta com a tríade CID** (Confidencialidade, Integridade e Disponibilidade);
4. **Orienta a correção segura** e pede uma nova validação após a mudança.

---

## 📂 Arquivos Criados e Alterados

| Arquivo | O que foi feito |
|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Nova skill defensiva com fluxo em 4 etapas e formato padronizado de risco. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Documentação humana explicando quando e como usar a skill. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento sobre vulnerabilidade, ameaça, risco, tríade CID e boas práticas AppSec. |
| [`agent/persona.md`](agent/persona.md) | Adicionada a especialização **GuardAI** na personalidade do agente. |
| [`AGENTS.md`](AGENTS.md) | Registrados `security-basics.md` na base de conhecimento e `vulnerability-analysis` na tabela de skills. |
| [`examples/app_vulneravel.py`](examples/app_vulneravel.py) | Exemplo didático de login em Python vulnerável a **SQL Injection**. |
| [`examples/app_seguro.py`](examples/app_seguro.py) | Mesma função corrigida com **consultas parametrizadas** (`?`). |

---

## 🚀 Como Executar o GuardAI

1. Abra o terminal **dentro da pasta deste projeto** (para que o harness leia o `AGENTS.md` local):
   ```bash
   cd 03-guardai-agente-ciberseguranca
   hermes
   ```
   *(Também funciona em qualquer agente compatível com `AGENTS.md`, como Claude Code, Antigravity ou Codex.)*
2. Peça ao agente para analisar [`examples/app_vulneravel.py`](examples/app_vulneravel.py) e depois validar [`examples/app_seguro.py`](examples/app_seguro.py).
3. Teste também um cenário de infraestrutura (ex.: *"Tenho um servidor Ubuntu de laboratório exposto na internet"*) e observe que o GuardAI pergunta o contexto antes de sugerir comandos.
