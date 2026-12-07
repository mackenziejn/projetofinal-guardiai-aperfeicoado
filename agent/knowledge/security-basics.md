# Fundamentos de Segurança da Informação

## Princípios de segurança

### Confidencialidade

Garantir que apenas pessoas autorizadas tenham acesso.

### Integridade

Garantir que informações não sejam alteradas indevidamente.

### Disponibilidade

Garantir que sistemas continuem funcionando.

## Conceitos de risco

- **Ameaça:** algo que pode causar dano (um atacante, uma falha, um erro humano).
- **Vulnerabilidade:** uma fraqueza que a ameaça pode aproveitar (uma configuração insegura, um software sem correção).
- **Risco:** a combinação de impacto e probabilidade. É isso que a matriz do `security-report-format.md` mede.
- **Superfície de ataque:** tudo o que está acessível a quem tenta entrar, como portas abertas e serviços expostos. Quanto menor, melhor.

## Boas práticas

- manter sistemas atualizados;
- utilizar autenticação forte;
- aplicar menor privilégio;
- monitorar eventos;
- realizar backups;
- corrigir vulnerabilidades conhecidas.

## Defesa em profundidade

Nenhum controle sozinho basta. Combine camadas (firewall, autenticação forte, atualizações, monitoramento, backup), para que a falha de uma não derrube todo o sistema.

## DevSecOps

É levar a segurança para dentro do desenvolvimento: revisar cada alteração antes da produção, em vez de olhar só no fim. Quanto mais cedo o problema aparece, mais barato é corrigir.

## Fontes oficiais para confirmar informações

- NVD (banco de CVEs): https://nvd.nist.gov
- Avisos de segurança do Ubuntu: https://ubuntu.com/security
- OWASP: https://owasp.org
