 # Fundamentos de Cibersegurança

Base conceitual de referência para o agente avaliar falhas, cenários e correções com critério técnico.

## 1. Conceitos Essenciais
- **Vulnerabilidade:** fraqueza ou falha em código, configuração, arquitetura ou processo que pode ser explorada (ex.: consulta SQL montada por concatenação de string).
- **Ameaça:** agente, ator ou evento capaz de explorar uma vulnerabilidade (ex.: atacante externo, credencial comprometida, erro operacional).
- **Risco:** resultado da combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** causado ao ambiente ou ao negócio.

## 2. Tríade CIA
- **Confidencialidade:** assegurar que dados e segredos sejam acessados apenas por entidades autorizadas.
- **Integridade:** garantir que informações, códigos e registros não sejam alterados ou corrompidos sem autorização.
- **Disponibilidade:** manter sistemas, serviços e dados acessíveis quando necessário.

## 3. Critérios de Avaliação
- **Impacto:** considere quais pilares da tríade CIA são afetados, sensibilidade dos dados, alcance lateral e custo de recuperação.
- **Probabilidade:** considere exposição (rede interna vs. internet), necessidade de autenticação, complexidade de exploração e existência de controles compensatórios.
- **Severidade:** sintetize Impacto + Probabilidade de forma consistente (Baixa, Média, Alta ou Crítica), explicitando premissas e lacunas de contexto.

## 4. Boas Práticas Defensivas
- **Menor privilégio:** conceder apenas as permissões mínimas necessárias para usuários, serviços e processos.
- **Validação e parametrização:** tratar toda entrada externa como não confiável e usar consultas parametrizadas.
- **Defesa em profundidade:** combinar controles preventivos, detectivos e corretivos (ex.: código seguro, firewall, logs, MFA).
- **Gestão de segredos:** armazenar chaves, tokens e senhas fora do código e do controle de versão; revogar credenciais expostas.
- **Resposta e continuidade:** manter logs úteis, monitorar anomalias e testar backups/restauração periodicamente.