# Ataque x defesa

| O que o atacante faz | Sinal que aparece | O que impede ou avisa |
|---|---|---|
| Digita uma aspa (`'`) sozinha para sondar | `usuario=%27 ... 500` | Erro do banco denuncia entrada crua; consulta parametrizada remove o erro |
| Escreve `marta' --` no campo usuário | `usuario=marta%27%20-- POST /login` | Consulta parametrizada: a aspa vira texto, não comando |
| Entra sem senha como administradora | `POST /login 302` (entrou) | O acesso não acontece na versão corrigida |
| Lê dados da área restrita | `GET / 200` logo após o 302 | Menor privilégio limita o que a conta do site pode ler |
| Tenta o mesmo na versão corrigida | `usuario=marta%27%20-- POST /login 401` | O login é negado. A tentativa fica no log |

**Para ler o log:** `302` depois de um `POST /login` é entrada que deu certo. `401` é tentativa barrada. Um `%27` no campo usuário é o sinal de alerta; terminando em `302`, é prioridade máxima.

O alerta automático por `%27` e o limite de tentativas são recomendações. Não foram implementados neste laboratório.
