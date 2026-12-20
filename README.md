# 🤖 DIO Agent — Mentor de Cibersegurança (Evolução do Desafio)

Evolução do **DIO Agent** (baseado no repositório da [DIO](https://dio.me)) com foco em mentoria de cibersegurança: em vez de responder direto, o agente pede contexto, avalia impacto, probabilidade e severidade e orienta correções e validação em ambiente controlado.

> ⚠️ **Aviso Ético:** Todos os testes (incluindo `app.py` e cenários de infraestrutura) foram feitos exclusivamente para fins educacionais e em ambiente autorizado.

---

## 🎯 Especialização e Porquê

Adaptei o agente para funcionar como mentor de AppSec/SecOps via arquivos Markdown (sem retreinar modelo), reforçando:
- Coleta de contexto mínimo antes de sugerir comandos ou alterações.
- Classificação de risco usando a tríade CIA e relação entre impacto, probabilidade e severidade.
- Condução pedagógica e validação pós-correção.

---

## 📁 Arquivos Criados ou Alterados

- `AGENTS.md`: adicionada a linha da skill `Análise de vulnerabilidades` na tabela e a referência a `agent/knowledge/security-basics.md` na base de conhecimento.
- `agent/persona.md`: acréscimo de diretrizes de mentoria em cibersegurança (perguntar antes de agir e foco defensivo).
- `agent/knowledge/security-basics.md`: base conceitual (vulnerabilidade, ameaça, risco, tríade CIA e boas práticas).
- `skills/vulnerability-analysis/SKILL.md`: roteiro seguido pelo agente (com `name` e `description`).
- `skills/vulnerability-analysis/README.md`: explicação da skill para leitura humana.
- `app.py`: exemplo de login com `sqlite3` já corrigido com consulta parametrizada (`WHERE username = ? AND password = ?`).

---

## 🧩 Skills do Agente

| Skill | Para que serve | Exemplo de uso |
|-------|----------------|----------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas com contexto, MITRE ATT&CK, risco e validação | "Revise o login em app.py e me guie na mitigação." |

---

## 🚀 Como Rodar no Harness

1. Abra o terminal integrado do VS Code **na raiz do projeto** (onde ficam `AGENTS.md` e `skills/`).
2. Inicie o **Hermes** conforme a documentação do harness (no Windows, se o binário nativo não estiver no `PATH`, use o ambiente configurado para o projeto, como WSL2).
3. Envie o cenário ou peça a revisão de `app.py` para acionar a skill `vulnerability-analysis`.

### Melhoria Escolhida
Padronização da análise defensiva com foco em **contexto antes de comandos** e **avaliação de impacto, probabilidade e severidade** conectada à tríade CIA, além da validação do `app.py` parametrizado.

---

## 🖼️ Evidências

Adicione suas capturas em `images/` (e confirme que os arquivos existem antes de publicar):
- `images/analise-app-py.png` — Análise inicial e validação após parametrização do `app.py`.
- `images/perguntas-contexto.png` — Agente pedindo contexto antes de sugerir comandos.
- `images/comparacao-chat.png` — Comparação com chat genérico (opcional).