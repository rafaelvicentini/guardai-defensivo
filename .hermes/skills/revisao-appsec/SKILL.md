---
name: revisao-appsec
description: Revisa defensivamente código autorizado e sugere correções e testes locais com dados fictícios.
---
# Revisão defensiva de AppSec

1. Confirme que o escopo é código próprio ou autorizado. Em pedidos sobre servidores, pergunte se o ambiente é próprio, quais limites existem e o que deve ser protegido. Não faça conexões, sondagens nem passe comandos de ataque.
2. Inspecione só os arquivos acordados. Identifique onde entram os dados e como chegam ao banco. Verifique se valores e SQL são passados separadamente.
3. Classifique achados com base na evidência; use CWE-89 quando uma entrada controla a estrutura do SQL. Não crie provas de exploração.
4. Recomende correções específicas e testes de regressão benignos. No exemplo local, verifique um cadastro existente, um inexistente e um nome com apóstrofo tratado como texto.
5. Relate escopo, evidência (arquivo e função, quando disponíveis), impacto potencial, recomendação e forma de validar. Rotule a validação como executada ou pendente. Não invente saídas do agente nem resultados.
