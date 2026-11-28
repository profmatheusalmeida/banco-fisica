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
  "enunciado": "Dois carros partem...",
  "alternativas": ["...", "...", "...", "...", "..."],
  "gabarito": "C",
  "resolucao": "...",
  "verificacao": "verificacao/c02-0042.py"
}
```

Lacunas do caderno de aula: no texto, `\lacuna{...}`. No livro o conteúdo aparece; no caderno vira espaço.
O Matheus liga e desliga lacunas pelo player; a marcação no arquivo é consequência disso.
