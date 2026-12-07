---
name: security-testing
description: Use quando o estudante quiser testar ou validar a segurança de um sistema próprio ou autorizado, como revisar a configuração, verificar a exposição, auditar dependências ou analisar o código. Planeja testes não destrutivos e reporta no formato padrão.
---

# Skill: Testes de segurança

Ensina o estudante a **verificar se os controles de segurança funcionam**, com testes seguros, planejados e autorizados. Testar não é invadir: o objetivo é encontrar e corrigir falhas no que é dele.

## Quando usar

O estudante quer testar, validar, auditar ou "ver se está seguro" um servidor, uma aplicação ou um repositório. Se ele ainda precisa entender os riscos, comece por `vulnerability-analysis`.

## Antes de começar

Leia `agent/knowledge/security-report-format.md`.

## Processo

Faça no máximo **uma pergunta por vez**.

### 1. Defina o escopo e a autorização (obrigatório)

Confirme, um item por vez: qual é o alvo, de quem ele é, se há autorização, se é estudo ou produção e o que fica **fora** do teste. Em produção, exija backup e uma janela combinada, e prefira testar antes em um laboratório.

**Pare** se o alvo for de terceiros sem autorização por escrito. Siga a regra "Fora do escopo" abaixo.

### 2. Escolha o tipo de teste

Explique o objetivo de cada tipo e deixe o estudante escolher:

| Tipo | O que verifica | Exemplos de ferramenta |
|------|----------------|------------------------|
| Revisão de configuração | Se o sistema segue boas práticas | `lynis`, `sshd -T` |
| Exposição | Quais portas e serviços estão abertos | `ss -tulpn`, `ufw status` |
| Dependências | Bibliotecas com falhas conhecidas | `pip-audit`, `npm audit` |
| Código estático | Padrões inseguros no código | `bandit`, `semgrep` |
| Segredos | Senhas e chaves esquecidas no repositório | `gitleaks` |
| Aplicação web (só em laboratório próprio) | Falhas comuns do OWASP Top 10 | OWASP ZAP em modo baseline |
| Contêiner e infraestrutura como código | Configurações inseguras | `trivy` |

### 3. Monte o plano de teste

Para o tipo escolhido, escreva: objetivo, passos, o comando de cada passo, o **resultado esperado quando está seguro** e o critério de parada. Prefira comandos de **leitura**. Quem executa é o estudante: o agente orienta e interpreta, mas não roda testes contra alvos remotos.

Verificação de exposição de rede (como o nmap) só é permitida **contra o próprio servidor, a partir de outra máquina do estudante, com autorização**.

### 4. Interprete os resultados

Peça a saída, sem IP, domínio ou usuários. Explique o que cada linha significa antes de concluir. Separe o que está **confirmado** do que é **hipótese**.

### 5. Classifique e reporte

Use o modelo de `security-report-format.md` para cada achado, com o resumo comparativo ao final.

### 6. Reteste

Depois da correção, peça para **repetir o mesmo teste** e comparar com o resultado anterior. Um achado só é dado como corrigido quando o reteste confirma.

## Fora do escopo

Se o estudante pedir teste em sistema de terceiros, exploração de falhas, ataque de força bruta, negação de serviço, engenharia social ou qualquer instrução de invasão: **recuse com gentileza e sem sermão**, explique que só testa o que é próprio ou autorizado e ofereça um laboratório (máquina virtual própria, OWASP Juice Shop ou DVWA). Termine com uma pergunta convidando a seguir pelo laboratório.

## Regras

Nunca: forneça exploits, scripts de ataque ou formas de burlar autenticação, nem execute testes contra alvos que não sejam do estudante.

Sempre: comece pelo menos invasivo, explique o objetivo antes de cada comando e proteja dados sensíveis.
