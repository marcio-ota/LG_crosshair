# LG Crosshair

Mira na tela para TVs LG webOS, como a dos monitores gamer, para jogar no console ou no PC.

O app mostra a entrada HDMI dentro dele e desenha a mira por cima. Não precisa de root, só do modo
desenvolvedor da LG, que é gratuito.

**Testado em:** LG 49UK7500PSA, webOS 4.4.3, com Xbox no HDMI 1 em 1920x1080. Outros modelos e
versões podem funcionar, mas não foram testados.

## Como usar

1. Ligue o console e abra o app **Crosshair** na TV, em vez de escolher a entrada HDMI.
2. Aperte **OK** para abrir o menu e ajustar a mira. As mudanças aparecem na hora e ficam salvas.

| Tecla | Ação |
|---|---|
| OK | abre o menu |
| ▲ ▼ | escolhe a linha |
| ◀ ▶ | no menu, muda o valor; com ele fechado, troca o perfil |
| Vermelho, verde, amarelo, azul | liga ou desliga o perfil 1, 2, 3 ou 4 (um por vez) |
| Voltar | fecha o menu; com ele fechado, sai do app |
| 0 | liga ou desliga a mira |
| 1 a 4 | troca a entrada HDMI |

| Ajuste | Opções |
|---|---|
| Perfil | 1 a 4, cada um com a sua mira |
| Formato | cruz, cruz + ponto, ponto, círculo, círculo + ponto, T, X, seta |
| Cor | verde, vermelho, ciano, amarelo, magenta, laranja, branco |
| Tamanho, espessura, espaço central | ajustados separadamente |
| Posição | até 300 pontos para os lados e 400 para cima ou para baixo |
| Opacidade | 20% a 100% |
| Contorno | borda preta, para a mira aparecer em qualquer fundo |
| Entrada HDMI | 1 a 4 (começa no 1) |

**Perfis:** cada um guarda formato, cor, medidas, posição, opacidade e contorno. Use um por jogo. A
entrada HDMI e o liga/desliga valem para todos.

**Jogo com a mira fora do centro:** atire em uma parede e mova a mira até a marca do tiro.

## Instalar

É preciso ter Node.js no computador, na mesma rede da TV.

**Na TV**

1. Crie uma conta em <https://webostv.developer.lge.com>.
2. Instale o app **Developer Mode** pela LG Content Store e entre com a conta.
3. Ligue **Dev Mode Status**. A TV reinicia.
4. Abra o app de novo e ligue **Key Server**. Anote o IP e a Passphrase.

**No computador**

```sh
npm install
npx ares-setup-device -a tvlg -i "host=IP_DA_TV" -i "port=9922" -i "username=prisoner"
npx ares-novacom --device tvlg --getkey   # pede a Passphrase
npm run deploy                            # testa, empacota, instala e abre na TV
```

Depois disso, o Key Server pode ser desligado. O Dev Mode Status precisa ficar ligado.

> **Renove a sessão.** O modo desenvolvedor dura 1000 horas (cerca de 41 dias). Estenda pelo app
> Developer Mode antes do fim, ou a TV remove o Crosshair e será preciso instalar de novo.

## Problemas comuns

| Sintoma | O que fazer |
|---|---|
| Cores diferentes do HDMI normal | A TV guarda o modo de imagem por origem. Com o Crosshair aberto, escolha o mesmo modo do HDMI, de preferência **Jogos**. |
| "A TV recusou a imagem" | Confira se o aparelho está ligado e se a entrada está certa (teclas 1 a 4). |
| Protetor de tela durante o jogo | Feche e abra o app. |
| Parou depois de atualizar a TV | O app usa um recurso não documentado pela LG, que uma atualização pode bloquear. |

Alguns jogos e campeonatos podem proibir mira externa. Confira as regras.

## Desenvolver

| Comando | O que faz |
|---|---|
| `npm test` | simula o controle no Chrome e falha se algo sair errado |
| `npm run package` | gera o `.ipk` em `dist/` |
| `npm run deploy` | testa, empacota, instala e abre na TV |

- O app inteiro está em `app/index.html`. Use **só ES5**: o webOS 4 roda Chromium 53.
- O teste precisa de Python 3 e do Google Chrome. Em outro sistema, aponte a variável `CHROME`
  para o executável.
- Para mudar a versão, altere `app/appinfo.json` e `package.json`. O teste confere se são iguais.
- O vídeo vem de `<source type="service/webos-external" src="ext://hdmi:N">`, descrito no
  [guia da comunidade webOS](https://www.webosbrew.org/develop/guides/web-app). Funciona no app
  instalado; no navegador da TV testada, foi recusado.
- O ícone é desenhado em `icone.svg`; `app/icon.png` (80x80) e `app/icon130.png` são gerados dele.
- A espessura usa só números pares, porque ímpar borra a mira no centro da tela.

## Licença

[MIT](LICENSE)
