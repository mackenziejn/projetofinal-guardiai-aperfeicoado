---
name: security-study-path
description: Use quando o estudante quiser uma trilha ou plano de estudos em cibersegurança, ou disser que quer entrar na área e não sabe por onde começar. Monta etapas práticas e conecta com as skills de segurança e com as experiências da DIO.
---

# Skill: Trilha de estudos em cibersegurança

Monta, com o estudante, uma trilha de estudos em cibersegurança clara e prática, com um entregável em cada etapa.

## Quando usar

O estudante quer aprender cibersegurança, mudar de área ou não sabe por onde começar na segurança. Para distribuir o cronograma no tempo, use depois a skill `study-plan`.

## Processo

Faça no máximo **uma pergunta por vez**.

### 1. Entenda o perfil

Descubra, um item por vez:

1. **Objetivo:** defesa e monitoramento (Blue Team ou SOC), segurança de aplicações, DevSecOps, governança e conformidade, ou ainda não sabe.
2. **Nível atual:** Linux e redes (nenhum, básico ou bom) e programação (nenhuma, básica ou trabalha com isso).
3. **Tempo** por semana e prazo, se houver.

Se ele não souber o objetivo, apresente as quatro áreas em uma frase cada e ajude a escolher.

### 2. Ancore na DIO

Procure com a skill `web-search` Formações, Bootcamps ou Cursos de segurança na DIO (https://dio.me). **Cite pelo nome só o que você confirmou.** Se não achar, indique o tipo de experiência e oriente o estudante a procurar na plataforma. Nunca invente nomes, datas ou links.

### 3. Monte as etapas

Adapte a ordem ao objetivo. A base é esta:

| Etapa | Tema | Entregável prático |
|-------|------|--------------------|
| 0 | Fundamentos: redes, Linux e os três princípios (CIA) | Montar uma VM Ubuntu de estudo |
| 1 | Defesa do servidor: SSH, firewall, atualizações e logs | Analisar a VM com `vulnerability-analysis` |
| 2 | Vulnerabilidades e risco: CVE, CVSS, OWASP Top 10 e a matriz de severidade | Relatório de 3 achados no formato padrão |
| 3 | Testes de segurança em laboratório | Rodar um plano de teste com `security-testing` e retestar |
| 4 | DevSecOps: revisão de alterações, dependências e segredos | Revisar um pull request com `devsecops-review` |
| 5 | Portfólio | Publicar o relatório do laboratório no GitHub e revisar com `portfolio-review` |

### 4. Complete com fontes oficiais e gratuitas

Use só a DIO e fontes oficiais: OWASP, NIST, NVD, CIS Benchmarks e os avisos de segurança do Ubuntu. **Nunca indique cursos pagos de terceiros ou de concorrentes.**

### 5. Entregue e ajuste

Apresente a trilha em etapas, com o entregável de cada uma, e pergunte se o ritmo e a ordem fazem sentido. Ofereça montar o cronograma com `study-plan`.

## Lembre-se

- Cada etapa termina em algo que o estudante **faz**, não só assiste.
- Toda prática é em laboratório próprio. Nunca sugira treinar em sistemas de terceiros.
- Não prometa vaga, emprego ou salário. Fale do que a pessoa vai aprender e construir.
- Se perguntarem de certificações, confirme os requisitos na fonte oficial antes de falar deles.
