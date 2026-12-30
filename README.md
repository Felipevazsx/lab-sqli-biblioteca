# A pergunta que vira ordem

Laboratório de pentest web sobre **SQL injection** no login (OWASP Top 10, família **Injection**): quando o site mistura o que a pessoa digita com o comando que ele manda ao banco de dados, e o dado vira ordem.

> **Não coloque este site na internet.** Ele tem uma falha de propósito. Use só no seu computador.
> A biblioteca, a equipe e os leitores são inventados.

## A ideia em uma comparação

Um porteiro lê em voz alta o bilhete que você entrega. Se o bilhete trouxer uma ordem e ele obedecer, o problema é o porteiro não separar *nome* de *ordem*. O site com a falha faz isso com o login: o que você escreve no campo usuário pode virar comando.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `alvo/` | O site da biblioteca em duas versões: com a falha (porta 5010) e corrigida (porta 5011) |
| `alvo/treino.py` | Um banco de mentira para treinar SQL no terminal, sem risco |
| `docs/` | [Relatório](docs/relatorio.md), [ataque x defesa](docs/ataque-x-defesa.md) e [mapa mental](docs/mapa-mental.md) |
| `evidencias/` | Imagens dos testes |

## Como rodar

Você precisa de Linux com Docker. A montagem usa internet; depois dela, o laboratório funciona sem.

```bash
cd alvo
cp biblioteca.env.exemplo biblioteca.env   # troque as duas senhas
sudo bash construir.sh
sudo bash ligar.sh
python3 testar.py                          # deve terminar com 12 de 12
```

## Como repetir o teste

1. Abra `http://127.0.0.1:5010` (a versão com a falha).
2. No campo **Usuário**, escreva `marta' --` (aspa colada no nome, espaço, dois tracinhos, espaço). No campo **Senha**, qualquer coisa.
3. Clique em **Entrar**. Você entra como a administradora **sem saber a senha dela**.
4. Repita em `http://127.0.0.1:5011` (corrigida). A resposta é "Usuário ou senha incorretos."

## Por que funciona

O site com a falha monta a consulta grudando o texto:

```python
consulta = "SELECT * FROM equipe WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
```

Com `marta' --` no usuário, a aspa fecha o nome e os dois tracinhos (`--`) transformam a conferência de senha em comentário ignorado. O banco acha a Marta e nunca checa a senha.

## Como corrigir

A versão corrigida usa **consulta parametrizada**: buracos `?` na pergunta e os valores entregues por fora. O banco trata o que vem por fora como dado puro, nunca como comando.

```python
consulta = "SELECT * FROM equipe WHERE usuario = ? AND senha = ?"
pessoa = banco.execute(consulta, (usuario, senha)).fetchone()
```

## Como detectar

Cada versão registra a tentativa no log, com a aspa codificada como `%27`:

```bash
sudo docker logs biblioteca-vulneravel | grep /login
```

Uma linha com `%27` no campo usuário é sinal de tentativa de SQL injection. Se terminar em `302` (entrou), o alerta é de prioridade máxima; `401` é tentativa barrada.

## Como foi feito

Estudei com uma IA (Claude Code) no papel de mentor. Ela preparou o site, os scripts de montagem e a base da documentação. Eu fiz o ataque, li o log e testei a versão corrigida.

## Limpeza

```bash
sudo docker rm -f biblioteca-vulneravel biblioteca-corrigida
```

Treina também: PTES, OSSTMM e OWASP WSTG (teste de SQL injection é o WSTG-INPV-05). Licença [MIT](LICENSE).
