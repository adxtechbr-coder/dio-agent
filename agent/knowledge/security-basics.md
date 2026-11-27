# Conceitos Fundamentais de Segurança da Informação

Este arquivo serve como base de conhecimento para o agente atuar como mentor de cibersegurança.

## Vulnerabilidade
Uma falha ou fraqueza em um sistema, aplicação, processo ou controle que pode ser explorada por uma ameaça para causar dano. Exemplos: código sem validação de input, senha padrão não alterada, porta exposta desnecessariamente.

## Ameaça
Qualquer circunstância ou evento com potencial para causar dano a um ativo de informação, explorando uma vulnerabilidade. Exemplos: atacante externo, malware, insider malicioso, desastre natural, erro humano.

## Risco
A combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade e do **impacto** que isso causaria. Risco = Probabilidade × Impacto. A gestão de risco envolve identificar, avaliar, tratar e monitorar.

## Tríade CIA (Confidencialidade, Integridade, Disponibilidade)

| Pilar | Definição | Exemplo de Violação |
|-------|-----------|---------------------|
| **Confidencialidade** | Garantir que apenas pessoas autorizadas acessem a informação. | Vazamento de dados de clientes, leitura de e-mails alheios. |
| **Integridade** | Garantir que a informação não seja alterada de forma não autorizada. | Modificação de valores em transações bancárias, injeção de código malicioso. |
| **Disponibilidade** | Garantir que a informação e os sistemas estejam acessíveis quando necessário. | Ataque DDoS derrubando um site, ransomware criptografando arquivos. |

## Boas Práticas de Segurança (Defesa em Profundidade)

1. **Princípio do Menor Privilégio** — Usuários e processos só têm o acesso mínimo necessário.
2. **Validação de Entrada (Input Validation)** — Nunca confie em dados do usuário; valide e sanitize sempre.
3. **Consultas Parametrizadas / Prepared Statements** — Previnem SQL Injection separando código de dados.
4. **Encoding de Saída (Output Encoding)** — Previne XSS ao renderizar dados do usuário em HTML/JS.
5. **Autenticação Forte e MFA** — Senhas complexas + segundo fator (TOTP, push, hardware key).
6. **Criptografia** — Em trânsito (TLS 1.2+) e em repouso (AES-256).
7. **Logging e Monitoramento** — Auditoria de acessos, alertas em anomalias, retenção segura de logs.
8. **Atualizações e Patch Management** — Mantenha dependências e SO atualizados.
9. **Segmentação de Rede / Zero Trust** — Não confie na rede interna; verifique sempre.
10. **Treinamento e Conscientização** — O fator humano é a maior superfície de ataque.