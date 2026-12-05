# GuardAI Defensivo

Projeto educacional de Engenharia de IA e segurança de aplicações. Especializa um agente para revisar código autorizado, explicar riscos e propor correções. Inspirado no projeto-base [DIO Agent](https://github.com/digitalinnovationone/dio-agent); este repositório separado contém os arquivos próprios da adaptação.

## O que foi feito
- Instruções, persona e base de conhecimento de AppSec.
- Skill local para Hermes: revisão estática, triagem de achados e validação defensiva.
- Exemplo local em Python e SQLite com consultas parametrizadas e dados fictícios.
- [Revisão de antes e depois e roteiro de avaliação](docs/avaliacao.md). O “antes” é descrito conceitualmente, não é um login vulnerável executável. O projeto não demonstra exploração nem acessa alvos externos.

## Rodar o exemplo e os testes
Requer Python 3.10 ou superior, sem dependências externas. Abra o terminal nesta pasta:

```powershell
python app.py
python -m unittest -v
```

No Windows, se `python` não estiver disponível, tente `py`.

## Experimentar no Hermes
1. Instale e configure um modelo seguindo o [guia de Windows do Hermes](https://hermes-agent.nousresearch.com/docs/user-guide/windows-native).
2. Clone este repositório e abra o terminal na pasta que contém `AGENTS.md`. Se baixou o ZIP, rode `git init` na pasta extraída antes de usar a descoberta de skills do projeto.
3. Revise os arquivos do projeto. Se confiar neles, rode `hermes skills trust` e depois `hermes` nessa mesma pasta. Veja a [documentação de skills locais](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills#project-local-skills).
4. Siga o [roteiro de avaliação](docs/avaliacao.md). O código local foi testado; a sessão interativa do Hermes ainda precisa ser verificada.

## Descrição curta para a DIO
Agente de revisão defensiva de código com persona, base de conhecimento e skill de AppSec. O exemplo em Python e SQLite demonstra consultas parametrizadas com dados fictícios e inclui testes automatizados.
