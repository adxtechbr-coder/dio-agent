# GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Desafio prático da DIO (Tech Expert: Isadora Ferrão). Este projeto especializa o DIO Agent para atuar como um mentor de cibersegurança, guiando o usuário na identificação, avaliação e correção de vulnerabilidades, sem treinar nenhum modelo (a especialização é feita 100% via arquivos Markdown).

## 🎯 A Especialização e o Porquê
A especialização transforma o agente genérico em um Analista de AppSec. Em vez de apenas cospe código, ele agora entende o contexto, avalia o risco (Impacto + Probabilidade = Severidade) e ensina o desenvolvedor a se defender. O objetivo é mostrar que é possível criar um agente de segurança robusto apenas com prompts estruturados (Skills) e bases de conhecimento.

## 📂 Arquivos Criados ou Alterados
- `skills/vulnerability-analysis/SKILL.md`: O roteiro que o agente segue para analisar falhas (contexto -> vulnerabilidade -> risco -> mitigação).
- `skills/vulnerability-analysis/README.md`: Explicação da skill para humanos.
- `agent/knowledge/security-basics.md`: Base de conhecimento sobre Tríade CIA, Risco e Vulnerabilidade.
- `agent/persona.md`: Persona ajustada para focar em mentoria de AppSec.
- `AGENTS.md`: Tabela de skills atualizada.
- `test/app_vulneravel.py` e `test/app_corrigido.py`: Exemplos práticos usados para testar o agente.

## 🚀 Como Rodar no Harness (Hermes)
1. Instale o Hermes (conforme documentação do repositório base).
2. Abra o terminal **na pasta raiz deste projeto**.
3. Execute o Hermes. O agente carregará automaticamente a nova skill e persona.
4. Peça a ele para analisar o arquivo `test/app_vulneravel.py` e veja a mágica acontecer.

## 🧪 Melhoria Escolhida
A melhoria foi focar na **Educação e Orientação**. O agente não apenas aponta a falha, mas classifica a severidade e ensina o conceito por trás da correção (ex: explicar por que consultas parametrizadas resolvem SQL Injection), atuando como um verdadeiro mentor.