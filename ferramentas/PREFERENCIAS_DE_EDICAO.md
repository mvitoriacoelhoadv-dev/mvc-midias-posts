# Preferências de edição

## Comunicação
- Tudo em português, inclusive as atualizações de andamento.

## Ritmo
- **Acelerar a fala quando for necessário e possível** (ex.: 1,1x a 1,2x), sem deixar a voz artificial, para manter o vídeo sempre o mais dinâmico possível.
- Cortar todas as pausas e respiros (nenhum silêncio acima de cerca de 0,2 s).

## Estilo padrão (aprovado no vídeo "Vende bem, mas o caixa nunca fecha")
- Formato 1080×1920, 30 fps, áudio normalizado em −14 LUFS.
- Gancho no segundo 0 com a frase mais forte do vídeo (repetida do meio).
- Headline fixa do início ao fim: fonte serifada preta em caixa branca, duas linhas, sendo a segunda entre parênteses.
- Alternância de layout a cada poucos segundos:
  - Tela dividida: gráfico animado em cima (40%) e a pessoa embaixo.
  - Tela cheia: título de capítulo no topo, em branco, com palavra-chave em dourado.
- Gráficos: fundo grafite #13171B com brilho dourado no topo, dourado #ECB431 e vermelho #E14A2F; fonte Inter, em minúsculas; elementos entram sincronizados com a fala.
- Legendas: 2 a 3 palavras, minúsculas, Inter Bold branca com sombra.
- Zoom alternado a cada corte para esconder os jump cuts.

## Vídeo-padrão
- O vídeo `video_editado_caixa_dividas.mp4` é o **padrão oficial** para todas as próximas edições (layout, headline, gráficos, legendas, ritmo).
- Os scripts que geraram esse vídeo estão em `edicoes/modelo/` (edl.py = cortes, base.py = união dos takes, comp.py = composição final, tr2.py = transcrição).
- Diferença para os próximos: aplicar aceleração leve (1,1x a 1,2x) quando possível.

---

# Padronização de conteúdo do Instagram (MVC Advocacia Bancária)

## Público e tom
- Empresários e pessoas endividadas com bancos: medo de perder a casa ou bens, de a conta ser travada, de a operação parar.
- Tom: acolhedor e firme, como alguém do lado do empresário. Primeiro nomeia o medo, depois explica, depois mostra o caminho.
- Linguagem simples, frases curtas, sem juridiquês. Sempre "você" e "sua empresa".
- **Limites da OAB (Provimento 205/2021):**
  - Sem promessa de resultado ("vamos zerar sua dívida", "garantimos").
  - Sem sensacionalismo nem alarmismo exagerado.
  - Sem preço, sem "consulta grátis", sem chamar o cliente direto para contratar.
  - O CTA é informativo: "fale com um especialista", "entenda seu contrato", "salve e compartilhe".

## Identidade visual (igual aos vídeos aprovados)
- Fundo grafite #13171B com brilho dourado no topo; dourado #ECB431 para destaque; vermelho #E14A2F para risco e dívida; texto branco.
- Fonte Inter (Bold/ExtraBold), em minúsculas nos títulos; uma palavra-chave em dourado por frase.
- Ícones: ✓ dourado (solução), ! vermelho (risco), ✗ cinza (mito).
- Assinatura discreta no rodapé: @ do perfil.

## Formatos
### 1. Estática com frase de impacto (1080×1350, 4:5)
- Fundo grafite, uma frase de no máximo 12 palavras, com a palavra-chave em dourado.
- Linha de apoio menor embaixo. @ no rodapé.

### 2. Foto normal (1080×1350)
- Foto da Dra. Maria Vitória (escritório, atendimento, bastidores).
- Faixa escura embaixo com uma frase curta, no mesmo estilo.

### 3. Carrossel (1080×1350, 6 a 10 slides)
1. **Capa:** gancho com o medo ou o erro ("o banco pode tomar sua casa por causa da empresa?").
2. **Problema:** a situação do empresário.
3. **a 4. Explicação:** o porquê, com gráfico simples (barra, cards, lista com ✓, ! e ✗).
4. **Mito × verdade**, ou um exemplo.
5. **O que fazer:** passos com ✓.
6. **Última:** CTA (salve, compartilhe, fale com um especialista) e @.
- Seta "arraste →" na capa; numeração discreta nos slides.

### 4. Vídeo direto (Reels 1080×1920)
- Igual aos 4 vídeos aprovados: gancho no segundo 0, headline serifada fixa, tela dividida com gráficos alternando com tela cheia, legendas, aceleração de 1,12x.

### 5. Vídeo React (Reels 1080×1920)
- **Metade de cima (1080×960):** vídeo base que está sendo reagido (notícia, fala de gerente ou banco, post de outro perfil), com crédito da fonte no canto.
- **Metade de baixo (1080×960):** Dra. Maria Vitória reagindo.
- Headline serifada fixa na linha de divisão.
- Legendas na metade de baixo; legenda do vídeo base em cima, menor.
- Áudio: o vídeo base toca; quando a Dra. fala, ele pausa (congela a imagem) ou baixa para cerca de −18 dB.
- Trechos curtos do vídeo base e sempre com comentário (uso justo / direito de crítica). Dar crédito à fonte.

## Legenda dos posts
- 1ª linha: gancho, que aparece antes do "mais".
- 3 a 5 parágrafos curtos.
- CTA informativo.
- 3 a 5 hashtags do nicho (#direitobancario #dividasbancarias #empresario …).

## Calendário-base (3 posts por dia)
- 08h: estática ou carrossel.
- 12h: vídeo (direto ou react).
- 19h: carrossel ou foto.

## Perfis de publicação
- Todo post vai para os 2 perfis: @mvitoriacoelho.adv (id 17841402425083349) e @mvc.advocaciabancaria (id 17841415816267561), via Windsor.ai (conector instagram).
- Identidade visual: adaptar à marca existente (logo MC, marrom escuro, dourado e bronze, versão creme), não à paleta do vídeo de referência.

## Hospedagem das mídias
- Repositório público no GitHub: mvitoriacoelhoadv-dev/mvc-midias-posts (só mídias que vão ao ar).
- Link direto: https://raw.githubusercontent.com/mvitoriacoelhoadv-dev/mvc-midias-posts/main/<pasta>/<arquivo>
- Netlify não serve: créditos da conta esgotados (o projeto vazio mvc-midias-posts ficou criado lá).

---
# PADRÃO OFICIAL DOS 4 ESTILOS (substitui a seção "Formatos" e a paleta grafite acima)
Modelos visuais e gerador: edicoes/modelos_post/ (gen.py, fontes Playfair Display + Montserrat, logo MC).
Paleta da marca: fundo marrom-preto (#2E160B → #0C0807) com brilho quente no topo; dourado em degradê (#F0D39A → #B08650);
vinho #8E2A22 (alerta/gancho); creme #F7F1E8 com marrom #4A2C18 (versão clara). Títulos Playfair; textos Montserrat.

1. Estática de impacto (1080×1350) — conexão emocional com o empresário
   - Rótulo pequeno espaçado "PARA O EMPRESÁRIO"; frase em 2 tempos: afirmação em Playfair branco + virada em Playfair itálico dourado.
   - Linha de apoio curta em cinza quente; logo MC dourado embaixo. Máx. ~25 palavras na arte.
   - Base nos dados: as estáticas emocionais ("O empresário não tem medo de trabalhar…", "Por trás de todo CNPJ existe um CPF…") foram as que mais alcançaram.

2. Carrossel técnico (1080×1350, 6–8 slides)
   - Capa escura: rótulo "GUIA PARA O EMPRESÁRIO", título Playfair com o número/promessa em dourado, "arraste →", contador 1/N.
   - Internos: número grande dourado (01, 02…), pergunta/título Montserrat Bold, explicação curta, caixa de destaque com "!" dourado.
   - Último slide claro (creme): frase de fechamento + Salve / Compartilhe / Fale com a nossa equipe + logo.
   - Fonte oficial sempre citada quando houver dado (Bacen, Serasa, Focus…).

3. React (1080×1920)
   - Topo: faixa vinho com palavra-gancho em Montserrat Black ("DESABOU!", "ATENÇÃO!"); vídeo viral/notícia preenchendo a metade de cima; crédito "fonte: …" no canto.
   - Divisão: selo dourado "REACT" + headline em caixa creme (Playfair marrom, 2ª linha itálica entre parênteses).
   - Metade de baixo: Dra. Maria Vitória; legendas Montserrat ExtraBold branca com palavra-chave dourada; logo MC pequeno no canto.
   - Vídeo base pausa/abaixa quando a Dra. fala; trechos curtos e sempre comentados.

4. Vídeo direto de opinião (1080×1920)
   - Mesma estrutura dos vídeos já editados (gancho no segundo 0, tela dividida ↔ tela cheia, aceleração 1,12x), agora nas cores da marca:
     painel marrom com gráficos dourados/vinho; headline em caixa creme; títulos de capítulo com palavra dourada.

## Rotina diária
- A usuária pede 3 posts por dia, dizendo o estilo e o horário. Fuso: America/Sao_Paulo.
- Fluxo: gerar arte com o padrão → subir em mvc-midias-posts/AAAA-MM-DD/ → agendar publicação (send_later) nos 2 perfis com legenda completa na mensagem.
- Legenda no padrão do perfil: 1ª linha = a frase da arte; 2–3 parágrafos curtos (cenário do empresário → orientação); frase de acolhimento;
  fecho com "⚖️ Informação também é uma forma de proteção." (ou variação); 4–5 hashtags, sempre #DireitoBancário e #MariaVitóriaCoelho.

## Perfis de referência (analisar quarta e sábado, 7h30)
@guedesecruz, @oliveiraecamiloadvogados, @biancathais.adv, @diegocruzadv, @advjoaocoelho
- Analisar só os posts de maior relevância: layout, linguagem, legenda, headline, tendências e notícias em alta.
- Usar como inspiração de formato e pauta; nunca copiar texto, arte ou vídeo deles.
- Leitura via Windsor.ai (conector instagram_public) ou versão de incorporação dos posts públicos.

## Meta de produção
- 3 posts por dia: 2 Reels + 1 estático. Pode transformar estático que deu certo em Reels e vice-versa.
- Foco em React: pelo menos 3 por semana.
- Pastas do Drive (Vídeos - CLAUDE): Fotos - Post Estático + Frase + Música / Takes - Vídeos mudos com frase + Música de Fundo /
  Vídeos Normais(Legenda + Efeitos Sonoros + Efeitos Visuais) / Vídeos React(Tela dividida) — cada uma com subpasta "Base(Editado)" de referências.

---
# REGRAS DE 03/12/2026 (substituem horários e estático anteriores)
- Horários fixos: 08h, 10h e 12h. Envio às 7h30; aprovação dos 3 às 08h; a última confirmação de cada post é o "Permitir uma vez" no horário.
- Intercalar foto e vídeo; nunca 2 estáticos seguidos. Vídeos alternam: normal / React / mudo com frase + música.
- Estático = FUNDO BRANCO, Poppins Bold preta à esquerda, frase + virada, rodapé com avatar MC + @ do perfil.
  Script: modelos_post/post_branco.py SAIDA "FRASE" "VIRADA" → SAIDA_mv.jpg e SAIDA_mvc.jpg (um por perfil).
