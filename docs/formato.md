# Formato de uma questão

Um arquivo por questão em `questoes/<assunto>/<id>.json`. O texto usa LaTeX entre `$...$` para as equações;
as macros (ex.: `\un{72}{km/h}`) valem igual no player (MathJax) e no livro (LaTeX).

```json
{
  "id": "c02-0042",
  "capitulo": 2,
  "arquetipo": "c02-a05",
  "tipo": "alternativas",          // alternativas | afirmativas | lacunas | vf
  "secao": "proposto",             // resolvido | proposto | vestibular
  "nivel": 2,                      // 1 a 3
  "trilha": "nucleo",              // nucleo | aprofundamento
  "perfil": "geral",               // geral | nacional
  "origem": "FC1 cap. 4 ex. 17",   // rastreio interno, nunca impresso
  "fonte_impressa": null,          // ex.: "UFRGS 2024", só em questões reais de vestibular
  "figura": "fig-c02-0042",        // código TikZ em figuras/
  "status": "rascunho",            // rascunho | revisar | aprovado
  "figura_desc": "descrição da figura (acessibilidade)",
  "historico": "escrita em 28/11/2026",
  "enunciado": "Dois carros partem...",
  "itens": [{"texto": "...", "valor": "V"}],          // só em vf (com valor) e afirmativas (sem valor)
  "alternativas": [{"texto": "...", "comentario": "erro provável que leva a ela"},
                   {"texto": "...", "comentario": null}],   // null = a correta
  "gabarito": "B",                 // conferido pelo script de montagem contra o null acima
  "resolucao": "fórmula completa primeiro, depois os valores; $$...$$ para equação destacada",
  "atencao": "recado para o aluno (opcional, raro)",
  "verificacao": "verificacao/c02-0042.py"
}
```

Lacunas do caderno de aula: no texto, `\lacuna{...}`. No livro o conteúdo aparece; no caderno vira espaço.
O Matheus liga e desliga lacunas pelo player; a marcação no arquivo é consequência disso.

## Teoria
`teoria/capNN.json`: lista de blocos (`secao`, `paragrafo`, `equacao` com `numero`, `destaque` e `lacuna`, `atencao`,
`questao` com `como: "resolvido"`). Lacunas no texto: `\lacuna{...}`. O player guarda o que o Matheus liga, desliga
ou cria nas coleções `lacunas` e `lacunasNovas` do banco do artefato; ao consolidar, isso volta para os arquivos.

## Banco antigo
`scripts/importar_fc_antigo.py` traz as questões aprovadas da Física Clássica (capNN_*.py) para este formato,
ligando cada uma ao arquétipo pelo campo `no_banco` do inventário.
