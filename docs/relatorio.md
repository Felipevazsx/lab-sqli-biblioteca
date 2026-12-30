# Relatório: entrada sem senha por SQL injection no login

| | |
|---|---|
| Alvo | Biblioteca do Bairro, site fictício de laboratório |
| Data | 30/12/2026 |
| Autor | Felipe Vaz |
| Classificação | CWE-89; A05:2025 Injection (OWASP Top 10); WSTG-INPV-05 |
| Gravidade | CVSS 3.1: **9.8 (crítica)**, `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` |
| Situação | Corrigida e retestada |

## Resumo

A tela de login da área da equipe aceitava comandos SQL pelo campo usuário. Com a entrada `marta' --`, foi possível entrar como a administradora sem saber a senha dela, porque a conferência de senha era desligada pelo comentário.

## Escopo e regras

- **Dentro:** `127.0.0.1:5010` (com a falha) e `127.0.0.1:5011` (corrigida), em uma máquina virtual própria.
- **Fora:** qualquer outro endereço.
- Durante o ataque, a máquina ficou sem internet ([evidência](../evidencias/01-isolamento.png)).
- Dados todos inventados.

## Método

Teste manual no navegador, com orientação. Na preparação, o script `testar.py` enviou uma aspa no fim do usuário (`marta'`) e a versão com a falha respondeu com erro 500, sinal de que a entrada chegava crua à consulta. Referência: OWASP WSTG-INPV-05 (Testing for SQL Injection).

## Passo a passo

1. Tela de login no ar em `127.0.0.1:5010` ([evidência](../evidencias/02-login-no-ar.png)).
2. Campo **Usuário**: `marta' --`. Campo **Senha**: qualquer valor ([evidência](../evidencias/03-comando-digitado.png)). Na imagem há três tracinhos; o efeito é o mesmo, porque dois já iniciam o comentário.
3. O site entrou como **Marta Exemplo, administradora**, exibindo as "Multas dos leitores", sem a senha correta ([evidência](../evidencias/04-prova-da-falha.png)).

## Causa

A consulta era montada por concatenação de texto:

```python
consulta = "SELECT * FROM equipe WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
```

Com `marta' --`, a consulta efetiva vira `... WHERE usuario = 'marta' --' AND senha = '...'`. A aspa fecha o nome; `--` comenta o resto, inclusive a checagem de senha.

## Impacto

Acesso administrativo completo sem credencial. Um atacante leria e, dependendo das rotas, alteraria dados da equipe e dos leitores. Em um sistema real, SQL injection costuma permitir ler todo o banco. Daí a gravidade crítica.

## Achado adicional

As senhas da equipe ficavam guardadas em **texto puro** na tabela. O correto é guardar apenas o *hash* da senha (por exemplo com bcrypt), para que nem quem lê o banco descubra a senha original.

## Rastro e detecção

O site registra a tentativa, com a aspa codificada como `%27`:

```text
2026-12-30T10:43:52-0300 ip=172.17.0.1 usuario=marta%27%20-- POST /login 302
```

O `%27` é a aspa; o `302` indica que o login **deu certo** (uma tentativa barrada seria `401`) ([evidência](../evidencias/05-rastro-no-log.png)). A senha nunca é registrada. Regra de detecção sugerida: alertar quando `%27` ou `%22` aparecer no campo usuário, com prioridade máxima se a resposta for `302`.

## Correção

A busca passou a usar consulta parametrizada:

```python
consulta = "SELECT * FROM equipe WHERE usuario = ? AND senha = ?"
pessoa = banco.execute(consulta, (usuario, senha)).fetchone()
```

O banco trata os valores entregues por fora como dado puro. A aspa deixa de ter poder e vira um caractere comum do texto. Defesa em camadas: dar à conta do site o **menor privilégio** no banco reduz o estrago caso outra falha escape.

## Reteste

Na porta 5011, a mesma entrada `marta' --` foi negada com "Usuário ou senha incorretos." (401) ([evidência](../evidencias/06-bloqueio.png)).

## Conclusão

No site com a falha, a aspa digitada virou comando e o banco deixou de conferir a senha. Na versão corrigida, com a consulta parametrizada, a mesma aspa virou só texto e o acesso foi negado.

## Referências

- [OWASP Top 10:2025, A05 Injection](https://owasp.org/Top10/2025/A05_2025-Injection/)
- [OWASP WSTG — Testing for SQL Injection](https://owasp.org/www-project-web-security-testing-guide/)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
