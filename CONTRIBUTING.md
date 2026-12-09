# Como contribuir

Obrigado por quereres ajudar o KCU Estúdio. Neste piloto aceitamos **um só tipo de contributo: receitas de estilo de vídeo** (texto que diz ao Estúdio que aspeto o vídeo deve ter).

## O que aceitamos e o que não aceitamos

| Aceitamos | Não aceitamos |
|---|---|
| Uma receita de estilo em JSON, no [formato](formatos/estilo-video.schema.json) | Código, scripts, plugins ou skills |
| Texto teu, escrito por ti | Texto copiado de outros sítios, de cursos ou de packs pagos |
| Português ou inglês | Links, nomes de marcas de terceiros, pessoas reais |

## Duas formas de enviar

1. **Sem saber Git (recomendado):** abre um pedido em [Issues → Novo estilo de vídeo](../../issues/new?template=novo-estilo.yml) e preenche o formulário.
2. **Com Git:** faz fork, junta `estilos/o-teu-id.json`, corre `python ferramentas/validar.py` e abre um pull request. Assina cada commit com `git commit -s` (ver abaixo).

O validador corre sozinho em cada pull request. Se der erro, diz-te o quê e porquê.

## O que acontece ao teu contributo

- Reviso no máximo **5 contributos por semana**, por ordem de chegada. Se a fila crescer, espera um bocadinho.
- Se for aceite, entra neste repositório (MIT) e pode entrar no **KCU Estúdio**, incluindo nas versões pagas.
- O teu nome de utilizador fica nos [créditos](CREDITOS.md) e na ficha do estilo.
- Se não for aceite, explico porquê no pedido.

## Direitos sobre o que envias (lê antes de enviar)

Tudo neste repositório é **[MIT](LICENSE)**, e o teu contributo também fica MIT. Na prática:

1. **É teu.** Escreveste-o tu e tens o direito de o enviar. Isto é o [Developer Certificate of Origin 1.1](https://developercertificate.org/): no Git assinas cada commit com `git commit -s`; no formulário, marcas a caixa.
2. **Qualquer pessoa o pode usar**, incluindo o KCU Estúdio nas versões pagas, desde que mantenha o aviso de autoria (o teu nome nos [créditos](CREDITOS.md)).
3. **Continua a ser teu.** Podes usar o teu texto onde quiseres.
4. Não recebes pagamento pelo contributo.

A marca KCU, os logótipos e as imagens não entram na licença: ver [MARCA.md](MARCA.md).

## Regras de convivência

Sê simpático, critica ideias e não pessoas. Spam, publicidade e conteúdo ofensivo são apagados sem aviso.

Dúvidas? Pergunta no [Discord do KCU Estúdio](https://discord.gg/PB48nVT9Ze).
