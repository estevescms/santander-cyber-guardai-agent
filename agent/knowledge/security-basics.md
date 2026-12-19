# Fundamentos de Cibersegurança (GuardAI)

Este arquivo fornece a base conceitual defensiva usada pelo **GuardAI** ao analisar vulnerabilidades e orientar estudantes.

## 1. Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** Uma fraqueza ou falha em um sistema, código ou configuração que pode ser explorada (ex.: concatenar input do usuário em uma query SQL).
- **Ameaça:** Qualquer agente, evento ou circunstância com potencial de causar dano explorando uma vulnerabilidade (ex.: atacante automatizado, malware, erro humano).
- **Risco:** A combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio ou sistema.

## 2. Tríade CID (CIA Triad)

Toda análise de segurança avalia quais pilares são afetados:
- **Confidencialidade:** Garantir que apenas pessoas ou sistemas autorizados acessem os dados (ex.: vazamento de senhas fere a confidencialidade).
- **Integridade:** Garantir que os dados e sistemas não sejam alterados de forma indevida (ex.: adulteração de registros no banco).
- **Disponibilidade:** Garantir que o sistema e os dados estejam acessíveis quando necessários (ex.: indisponibilidade causada por ransomware ou DoS).

## 3. Boas Práticas Essenciais de AppSec e Infraestrutura

1. **Nunca confie em entradas do usuário:** Use sempre validação de tipo/formato e **consultas parametrizadas** (*Prepared Statements*) para evitar SQL Injection.
2. **Princípio do Menor Privilégio:** Dê a usuários, processos e bancos de dados apenas as permissões estritamente necessárias.
3. **Defesa em Profundidade:** Combine controles (firewall + autenticação forte/MFA + validação no código + logs/monitoramento).
4. **Segredos fora do código:** Nunca salve senhas, tokens ou chaves de API diretamente em arquivos `.py` ou repositórios Git; use variáveis de ambiente.
