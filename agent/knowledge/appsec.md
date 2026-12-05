# Base de conhecimento: AppSec
- **CWE-89** classifica a injeção de SQL. Entrada de usuário deve ser enviada separadamente da estrutura do comando. A biblioteca SQLite do Python usa `?` para marcadores e recebe os valores como um argumento separado de `execute`.
- A revisão estática rastreia a origem da entrada até a chamada ao banco. Se a entrada só aparece no argumento de parâmetros, ela é tratada como dado naquela chamada. Isso não substitui validação de autenticação, controle de acesso ou auditoria do restante do app.
- **CWE** classifica tipos de fraqueza. **MITRE ATT&CK** descreve comportamentos observados de adversários. Não infira uma técnica ATT&CK de uma fraqueza de código sem evidência do contexto.
- Fonte: [MITRE CWE-89](https://cwe.mitre.org/data/definitions/89.html).
