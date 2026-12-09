# REV Media Studio

Programa de projeção e transmissão da **REV Church**: letras, Bíblia, avisos e transmissão ao vivo no YouTube.

É uma versão modificada do **[FreeShow](https://github.com/ChurchApps/FreeShow) 1.6.7**, criado pela ChurchApps e
publicado sob a licença **GPL-3.0**. O crédito é todo do projeto original. Este repositório publica o código-fonte
modificado, como a licença exige. Veja `MODIFICACOES-REV.md` para a lista do que mudou e o arquivo `LICENSE`.

## Baixar

Baixe o instalador na página de [Releases](../../releases):

| Computador | Arquivo |
|---|---|
| Mac com chip Apple (M1, M2, M3...) | `REV-Media-Studio-*-arm64.dmg` |
| Mac com chip Intel | `REV-Media-Studio-*-x64.dmg` |
| Windows | `REV-Media-Studio-*-x64.exe` |

### Primeira abertura (o instalador não tem assinatura digital)
- **Mac:** abra o programa uma vez. Se aparecer o aviso, vá em **Ajustes do Sistema > Privacidade e Segurança**,
  role até o fim e clique em **Abrir Mesmo Assim**.
- **Windows:** se aparecer "O Windows protegeu o computador", clique em **Mais informações** e depois em **Executar assim mesmo**.

## O que mudou em relação ao FreeShow
- Nome, ícone e logo da REV.
- Cópia do culto gravada no computador (MP4) durante a transmissão.
- Modelos de lower third (letra e Bíblia) já instalados.
- Serviços online do FreeShow desligados (controle remoto pela internet, interações, atualização automática, estatísticas).

## Compilar
```bash
npm ci
npm run build
npx electron-builder --config config/building/electron-builder.yaml --dir
```

Sem garantia de funcionamento. Licença: GPL-3.0 (veja `LICENSE`).
