<div align="center"><a name="readme-top"></a>

<img src=".github/capa.png" alt="KCU Estúdio Comunidade" width="100%">

# KCU Estúdio Comunidade

**Cria estilos de vídeo para o KCU Estúdio, com crédito ao teu nome.**

[▶️ YouTube](https://www.youtube.com/@KCUuLab) · [💬 Discord](https://discord.gg/PB48nVT9Ze) · [🎬 KCU Estúdio](https://whop.com/kcu-estudio-8e1c/) · [💡 Ideias](https://github.com/orgs/KCUuLAB/discussions/categories/ideas)

[![][licenca]](LICENSE) [![][commit]](https://github.com/KCUuLAB/kcu-estudio-comunidade/commits) [![][discord]][discord-link] [![][youtube]][youtube-link] [![][instagram]][instagram-link]

</div>

<details>
<summary><kbd>Índice</kbd></summary>

- [🧩 O que é](#-o-que-é)
- [✨ Como é um estilo](#-como-é-um-estilo)
- [📨 Enviar um estilo](#-enviar-um-estilo)
- [🛡️ Segurança](#-segurança)
- [🔒 O que fica fechado](#-o-que-fica-fechado)
- [❓ Perguntas](#-perguntas)
- [💬 Comunidade](#-comunidade)
- [📜 Licença](#-licença)

</details>

> **Piloto de 6 semanas (9 dez 2026 – 20 jan 2027).** Abrimos uma parte pequena do KCU Estúdio à comunidade para ver se resulta. O resto da app continua fechado. Ver [PILOTO.md](PILOTO.md).
>
> *Community pilot: write video style recipes for KCU Estudio. Text only, with credit. (In Portuguese.)*

## 🧩 O que é

O KCU Estúdio faz vídeos com IA. Cada vídeo segue um **estilo**: uma receita em texto que diz que aspeto deve ter (formas, cores, letras, movimento, luz).

Aqui podes **escrever estilos novos**. Os melhores entram no KCU Estúdio, com o teu nome nos créditos.

Os estilos aceites aparecem no Estúdio em **Dark › Estilos**, marcados «Comunidade» e com o teu nome. Antes de entrar, o Estúdio volta a verificar cada um.

<div align="right">

[![][voltar]](#readme-top)

</div>

## ✨ Como é um estilo

Um ficheiro JSON pequeno, só com texto. Exemplo ([`estilos/recorte-de-papel.json`](estilos/recorte-de-papel.json)):

```json
{
  "id": "recorte-de-papel",
  "nome": "Recorte de papel",
  "desc": "Camadas de papel colorido recortado, com sombras suaves entre elas, como um teatro de papel.",
  "receita": "Style: layered paper cut-out. Every shape is a flat piece of matte coloured paper...",
  "paleta": ["#f4e9d8", "#e8b4a0", "#c96f53", "#6a8caf", "#2f3e46"],
  "autor": "KCUuLAB",
  "licenca": "MIT"
}
```

As regras de cada campo estão em [`formatos/estilo-video.schema.json`](formatos/estilo-video.schema.json).

<div align="right">

[![][voltar]](#readme-top)

</div>

## 📨 Enviar um estilo

| Forma | Para quem |
|---|---|
| **[Formulário «Novo estilo de vídeo»](../../issues/new?template=novo-estilo.yml)** | Toda a gente, sem saber Git |
| Pull request com `estilos/o-teu-id.json` | Quem usa Git (assina com `git commit -s`) |

Antes de enviar, lê o [CONTRIBUTING.md](CONTRIBUTING.md): diz o que aceitamos e o que acontece aos direitos do que envias.

<div align="right">

[![][voltar]](#readme-top)

</div>

## 🛡️ Segurança

Os estilos vão parar a um modelo de IA, por isso o [validador](ferramentas/validar.py) recusa automaticamente:

- links e endereços;
- código, HTML e comandos;
- frases que tentam dar ordens à IA;
- campos a mais, textos muito curtos ou muito longos.

Corre sozinho em cada pull request (GitHub Actions) e eu reviso tudo à mão antes de aceitar.

<div align="right">

[![][voltar]](#readme-top)

</div>

## 🔒 O que fica fechado

O código do KCU Estúdio, as skills e receitas dos estúdios pagos e os packs **não** estão aqui nem vão estar neste piloto.

<div align="right">

[![][voltar]](#readme-top)

</div>

## ❓ Perguntas

<details>
<summary><b>Recebo alguma coisa por contribuir?</b></summary>

Crédito: o teu nome de utilizador fica nos [créditos](CREDITOS.md) e na ficha do estilo. Não há pagamento.

</details>

<details>
<summary><b>Posso usar o meu estilo noutros sítios?</b></summary>

Sim. O texto continua a ser teu e fica publicado sob MIT.

</details>

<details>
<summary><b>Quanto tempo demora a resposta?</b></summary>

Reviso até 5 contributos por semana, por ordem de chegada.

</details>

<div align="right">

[![][voltar]](#readme-top)

</div>

## 💬 Comunidade

| | |
|---|---|
| 💬 **[Discord do KCU Estúdio](https://discord.gg/PB48nVT9Ze)** | Conversa, tira dúvidas e pede ajuda privada por ticket. |
| 💡 **[Ideias no GitHub](https://github.com/orgs/KCUuLAB/discussions/categories/ideas)** | Propõe melhorias: as boas entram, com o teu nome. |
| ▶️ **[KCU Lab no YouTube](https://www.youtube.com/@KCUuLab)** | Vídeos completos, do início ao fim, sem cortes. |

<div align="right">

[![][voltar]](#readme-top)

</div>

## 📜 Licença

[MIT](LICENSE): podes usar, alterar e partilhar tudo, também para fins comerciais, mantendo o aviso de autoria.

**Marca e imagens:** o nome KCU, os logótipos e as imagens são do KCU Lab, com todos os direitos reservados. Ver [MARCA.md](MARCA.md).

<div align="right">

[![][voltar]](#readme-top)

</div>


[voltar]: https://img.shields.io/badge/VOLTAR_AO_TOPO-151515?style=flat-square&labelColor=black
[discord]: https://img.shields.io/badge/Discord-comunidade-5865F2?style=flat-square&labelColor=black&logo=discord&logoColor=white
[discord-link]: https://discord.gg/PB48nVT9Ze
[instagram]: https://img.shields.io/badge/Instagram-kcuu.lab-E4405F?style=flat-square&labelColor=black&logo=instagram&logoColor=white
[instagram-link]: https://www.instagram.com/kcuu.lab/
[youtube]: https://img.shields.io/badge/YouTube-KCU_Lab-FF0000?style=flat-square&labelColor=black&logo=youtube&logoColor=white
[youtube-link]: https://www.youtube.com/@KCUuLab
[loja]: https://img.shields.io/badge/Loja-Whop-FA4616?style=flat-square&labelColor=black
[loja-link]: https://whop.com/kcu-services/
[licenca]: https://img.shields.io/badge/licença-MIT-E2B04A?style=flat-square&labelColor=black
[commit]: https://img.shields.io/github/last-commit/KCUuLAB/kcu-estudio-comunidade?style=flat-square&labelColor=black&color=E2B04A&label=atualizado
