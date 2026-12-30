# Mapa mental

```mermaid
mindmap
  root((SQL injection))
    O que é
      O site mistura o texto do usuário com o comando SQL
      O dado digitado vira ordem
      Porteiro que obedece ao bilhete
    Como acontece
      A consulta é montada grudando texto
      A aspa fecha o campo antes da hora
      Os dois tracinhos comentam o resto
    Por que acontece
      O programa confia na entrada do usuário
      Não separa dado de comando
    Onde procurar
      Login, busca, filtro, cadastro
      Todo campo que o usuário preenche
      Páginas, aplicativos e APIs
    Como defender
      Consulta parametrizada com ?
      Menor privilégio da conta no banco
      Guardar hash da senha, nunca texto puro
      Alertar aspa (%27) no campo usuário
```

**Para suspeitar de SQL injection:** digite uma aspa simples (`'`) no campo. Se o site responder com erro do banco ou mudar de comportamento, a entrada chega crua à consulta — e merece mais testes.
