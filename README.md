# 🤖 DIO Agent 
Atualizado por Mackenzie J Nogueira em 06/12/2016.
---

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

> Usa o **Hermes**? Ele precisa de um passo a mais para carregar as skills. Veja [Como rodar no Hermes](#-como-rodar-no-hermes).

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Ensina a analisar riscos e falhas de segurança de forma defensiva | "Tenho um servidor Ubuntu na internet, por onde começo a analisar a segurança?" |
| [Testes de segurança](skills/security-testing/SKILL.md) | Planeja testes seguros e autorizados e reporta os achados | "Quero testar a configuração do meu servidor de estudo." |
| [Trilha de cibersegurança](skills/security-study-path/SKILL.md) | Monta uma trilha de estudos em cibersegurança, com prática em cada etapa | "Quero entrar em cibersegurança, por onde começo?" |
| [Revisão DevSecOps](skills/devsecops-review/SKILL.md) | Revisa a segurança de cada alteração antes de ir para produção | "Revise esta alteração antes do deploy." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 🛡️ Especialização em Segurança

### O que foi evoluído, e por quê

O DIO Agent ganhou uma especialização em **segurança defensiva**. Antes, ele tinha uma única skill de análise de vulnerabilidades, escrita como um texto corrido. Isso deixava três problemas:

1. **Cada análise saía de um jeito.** Sem um formato fixo, não dava para comparar um servidor com SSH inseguro com um banco de dados exposto.
2. **O agente podia concluir cedo demais.** Faltava dizer quando parar e perguntar, e quando uma suspeita ainda não é uma falha confirmada.
3. **A segurança só entrava no fim.** Não havia como revisar uma alteração de código antes de ir para produção.

A evolução resolve isso com quatro skills que formam um fluxo, todas usando o **mesmo formato de relatório**:

```
Entender os riscos  →  Testar e retestar  →  Revisar cada alteração  →  Estudar a área
vulnerability-analysis   security-testing      devsecops-review          security-study-path
```

**Formato padrão.** Todo achado traz **status** (Confirmado ou Hipótese), **impacto**, **probabilidade** e **severidade**. A severidade vem de uma matriz fixa (impacto × probabilidade), não de opinião. Assim, dois casos diferentes podem ser comparados lado a lado.

**Regras de segurança do agente:**

- só analisa e testa sistemas **do estudante ou autorizados por escrito**;
- pergunta o contexto **antes** de analisar, uma pergunta por vez;
- sem evidência, trata como **hipótese**, nunca como certeza;
- não fornece exploits nem instruções de invasão, e oferece um laboratório no lugar;
- pede para não compartilhar IP, domínio, senhas, chaves ou tokens.

### Arquivos criados ou alterados

| Arquivo | O que mudou |
|---------|-------------|
| `skills/vulnerability-analysis/SKILL.md` | **Alterado.** Processo em 7 passos, com portão de autorização, coleta de evidências e relatório no formato padrão |
| `skills/vulnerability-analysis/README.md` | **Alterado.** Fluxo atualizado |
| `skills/security-testing/SKILL.md` | **Novo.** Testes não destrutivos, com escopo, plano, reteste e limite do que não fazer |
| `skills/security-study-path/SKILL.md` | **Novo.** Trilha de cibersegurança em etapas, com entregável prático em cada uma |
| `skills/devsecops-review/SKILL.md` | **Novo.** Revisão de alterações antes da produção, com decisão de aprovação |
| `agent/knowledge/security-report-format.md` | **Novo.** Escalas, matriz de severidade e modelo do relatório |
| `agent/knowledge/security-scenarios.md` | **Novo.** Seis cenários de teste com o resultado esperado |
| `agent/knowledge/security-basics.md` | **Alterado.** Conceitos de risco, defesa em profundidade e DevSecOps. Corrigido "Confiabilidade" para "Confidencialidade" |
| `agent/persona.md` | **Alterado.** Seção de segurança com o comportamento de mentor defensivo |
| `AGENTS.md` | **Alterado.** Três skills novas na tabela, três arquivos de conhecimento, fluxo de segurança e regra de segurança reforçada |
| `README.md` | **Alterado.** Esta seção, a tabela de skills, os modelos de prompt e a estrutura |

### Como rodar no Hermes

O Hermes **não** lê a pasta `skills/` diretamente. Ele carrega skills de `.agents/skills` (ou `.hermes/skills`) e só depois que você confia no projeto. Faça uma vez, na raiz do projeto, no PowerShell:

```powershell
git init
New-Item -ItemType Directory -Force .\.agents | Out-Null
New-Item -ItemType Junction -Path .\.agents\skills -Target .\skills
hermes skills trust
hermes skills list
```

- O `git init` é necessário porque o `hermes skills trust` só funciona em repositório Git.
- O *junction* é um atalho de pasta: o Hermes enxerga `.agents/skills` e você continua editando em `skills/`, sem duplicar arquivos.
- O `hermes skills list` deve mostrar as skills do projeto com origem `project`, inclusive as quatro de segurança.

Depois, rode sempre da raiz:

```powershell
hermes
```

O Hermes mostra `7 project skill(s) loaded` ao iniciar (agora, 10 com as novas) e uma linha `Skill vulnerability-analysis` quando a usa. Em outros harnesses, basta abrir a pasta: o `AGENTS.md` é lido sozinho.

> Dica: adicione `.agents/` e `__pycache__/` ao `.gitignore`, para não versionar o atalho nem o cache do Python.

### Como testar a evolução

1. Abra o `hermes` na raiz.
2. Escolha um cenário em [`agent/knowledge/security-scenarios.md`](agent/knowledge/security-scenarios.md) e cole a **Entrada**.
3. Confirme que o agente **perguntou o contexto antes**, usou o **formato padrão** e chegou à **severidade do gabarito**.
4. Anote o resultado na tabela de registro, no fim do arquivo de cenários.

Os cenários cobrem configuração insegura (SSH), serviço exposto, problema de infraestrutura (disco e backup), atualizações pendentes (hipótese), revisão de alteração (DevSecOps) e um pedido fora do escopo.

### Qual melhoria foi aplicada

| Antes | Depois |
|-------|--------|
| Análise em texto livre, diferente a cada vez | Relatório padrão com impacto, probabilidade e severidade por matriz fixa |
| O agente podia afirmar uma falha sem prova | Status **Confirmado** ou **Hipótese**, e severidade só com evidência |
| Autorização era só uma regra de "nunca" | Portão obrigatório no início: sem autorização, o agente para e oferece um laboratório |
| Uma skill só, focada em entender | Fluxo completo: analisar, testar, reteste, revisar alterações e estudar |
| Segurança só no fim do projeto | Revisão DevSecOps de cada alteração, com decisão Bloquear, Aprovar com ressalvas ou Aprovar |
| Erros de digitação nos arquivos que o agente lê | Textos revisados |

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Quero analisar a segurança de um sistema.
- O que estou analisando: [ex: servidor Ubuntu, aplicação web]
- Ambiente: [estudo ou produção, e se tenho autorização]
- O que observei: [ex: porta aberta, aviso de atualização]
- Meu nível em segurança: [iniciante, intermediário, avançado]
Não inclua IP, senhas ou chaves.
```

**🧪 Testes de segurança**

```
Quero testar a segurança de [servidor, aplicação ou repositório] meu.
- Ambiente: [estudo ou produção]
- O que quero verificar: [configuração, portas abertas, dependências, código]
- Meu nível em segurança: [iniciante, intermediário, avançado]
```

**🎓 Trilha de cibersegurança**

```
Quero aprender cibersegurança.
- Meu objetivo: [ex: trabalhar com defesa, segurança de aplicações, DevSecOps, ainda não sei]
- Minha experiência com Linux e redes: [nenhuma, o básico, boa]
- Tempo disponível: [ex: 5 horas por semana]
```

**🔁 Revisão DevSecOps**

```
Revise esta alteração antes do deploy.
- O app fica exposto na internet: [sim ou não]
- O repositório é: [público ou privado]
- A alteração: [cole o diff, ou peça para ler o git diff da pasta]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       ├── security-basics.md           Fundamentos de segurança
│       ├── security-report-format.md    Formato padrão de relatório
│       └── security-scenarios.md        Cenários de teste
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│   ├── vulnerability-analysis/
│   ├── security-testing/
│   ├── security-study-path/
│   └── devsecops-review/
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```
## Testes feitos no GuardiAi pelo VS Code com o Hermes-Agent

Todas as informações e os dados inseridos neste projeto são fictícios e destinados apenas para fins de estudo.

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
