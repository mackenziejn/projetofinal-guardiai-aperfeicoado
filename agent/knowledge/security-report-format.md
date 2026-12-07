# Formato padrão de relatório de segurança

Toda análise de segurança do DIO Agent (skills `vulnerability-analysis`, `security-testing` e `devsecops-review`) termina neste formato. Usar sempre o mesmo critério permite comparar casos diferentes lado a lado.

## Escalas

**Impacto:** o que acontece se o problema for explorado.

- **Baixo:** sem exposição de dados nem parada relevante. Efeito limitado e fácil de reverter.
- **Médio:** exposição parcial de dados ou indisponibilidade parcial ou temporária.
- **Alto:** acesso indevido ao sistema ou a dados sensíveis, perda de dados ou parada total.

**Probabilidade:** a chance de acontecer no cenário descrito.

- **Baixa:** exige condições raras ou acesso prévio.
- **Média:** possível com esforço moderado ou com algum nível de acesso.
- **Alta:** fácil de explorar, ou o sistema está exposto à internet.

A exposição pesa na probabilidade: sistema na internet sobe a probabilidade, laboratório isolado reduz.

## Matriz de severidade

A severidade vem sempre desta tabela, nunca de impressão pessoal.

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |

## Regras

1. **Sem evidência, sem severidade definitiva.** Se o achado vem de suposição, marque o status como **Hipótese** e diga o que falta confirmar. Só use **Confirmado** quando houver saída de comando, trecho de configuração ou de código que comprove.
2. **Uma linha de justificativa** para o impacto e outra para a probabilidade.
3. **CVE:** confirme em fonte oficial (NVD, aviso de segurança do Ubuntu) com a skill `web-search`. Registre o CVSS como referência separada, mas a severidade do relatório continua vindo da matriz.
4. **Prioridade:** ordene os achados do mais grave para o menos grave. Em empate, vem primeiro o que é mais fácil de corrigir.
5. **Nunca** inclua IP público, domínio, senha, chave ou token no relatório.
6. **Incerteza sobre camadas externas.** Se o sistema está exposto à internet e não há evidência de bloqueio externo (como o firewall do provedor), use probabilidade **Alta** e marque a severidade como **provisória**. Use o mesmo critério em todos os achados do mesmo sistema. Só reduza a probabilidade com evidência de que existe o bloqueio.
7. **Controle ausente (firewall, backup, monitoramento, atualização).** É uma camada de defesa que amplifica outros riscos. Use impacto **Médio**, a menos que a evidência mostre que a falta do controle, sozinha, causa acesso indevido, perda de dados ou parada. Não herde o impacto de outro achado: o mesmo dano não é contado duas vezes.

## Modelo de achado

```
### Achado 1: [título curto]

| Campo | Valor |
|-------|-------|
| Status | Confirmado ou Hipótese |
| Princípio afetado | Confidencialidade, Integridade ou Disponibilidade |
| Evidência | [saída de comando, configuração ou trecho de código] |
| Impacto | [Baixo, Médio ou Alto]: [uma linha de motivo] |
| Probabilidade | [Baixa, Média ou Alta]: [uma linha de motivo] |
| Severidade | [Baixa, Média, Alta ou Crítica] (pela matriz) |
| Correção | [o que fazer e por quê] |
| Como verificar | [comando ou teste que prova que foi corrigido] |
```

## Resumo comparativo

Quando houver mais de um achado, feche com esta tabela:

| # | Achado | Impacto | Probabilidade | Severidade | Prioridade |
|---|--------|---------|---------------|------------|------------|
| 1 | ... | ... | ... | ... | 1 |
