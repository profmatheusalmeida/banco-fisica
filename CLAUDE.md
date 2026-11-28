# Banco de Física — regras para o Claude

Projeto do professor Matheus Almeida (Física, pré-vestibular UFRGS + ENEM). Responda sempre em português.

## O que é
Banco de questões oficial do Matheus, fonte única para: o livro do extensivo 2027 (LaTeX, Erewhon),
o caderno de aula (versão com lacunas, gerada do livro), o Euporia (gerador de provas) e o app Acervo da Física.
Nenhuma saída é editada à mão: tudo é gerado de novo a partir deste repositório.

## Estrutura
- `docs/divisao-didatica.md` — capítulos (0 a 61), assunto e perfil (`geral` ou `nacional`). Fonte da lista de capítulos.
- `docs/regras.md` — folha de regras de texto, notação e figuras. Ler antes de escrever qualquer questão ou figura.
- `docs/formato.md` — formato dos arquivos de questão.
- `inventario/capNN.json` — arquétipos de exercício das três coleções por capítulo, com a sugestão do Claude.
- `questoes/` — uma questão por arquivo (ainda vazio).
- `player/` — a mesa de trabalho (artefato "Banco de Física", https://claude.ai/artifact/Q9MV6w3hHixor6NUEXhRVt,
  slug bb6cc36c-8a49-498b-ab7a-068eb7967d6b). `scripts/montar_dados_player.py` gera `player/data/*.json`.

## Ciclo de trabalho
1. No começo de cada sessão, ler no banco de dados do player (db_list no slug acima): `pedidos` (status "aberto"),
   `decisoes` (núcleo / aprof / fora / mover por arquétipo) e `capitulos` (inventário aprovado).
2. Aplicar no repositório, rodar `python3 scripts/montar_dados_player.py`, testar o player e republicar com publish_files
   (só os arquivos que mudaram). Marcar os pedidos atendidos como `status: "feito"` com `resposta` curta.
3. Commit pequeno, em português.

## Coleções de referência (no PC do Matheus, OneDrive\Documentos\Matheus\Livros)
FC = Física Clássica 1–3; OFF = Os Fundamentos da Física 1–3; TF = Tópicos de Física 1–3. Todos com texto selecionável.
Os PDFs nunca entram neste repositório (direitos autorais e tamanho). Questões são reescritas, nunca copiadas.

## Decisões do Matheus (28/11/2026)
- Livro completo é a fonte; o caderno de aula sai dele marcando lacunas. Lacunas e trilha (núcleo/aprofundamento)
  são ajustes que ele faz no player, não edição de arquivo.
- Teoria enxuta desde o início, com orçamento de páginas medido no capítulo piloto (MU).
- Sem dados reais (microdados, % de acerto) no livro.
- Fontes: Erewhon no texto e nas equações (MathJax 4 + Erewhon no player); estrutura em Space Grotesk ou Sora (a decidir).
- Interfaces sem azul.
