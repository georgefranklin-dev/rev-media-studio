# REV Media Studio

Versão modificada do FreeShow 1.6.7 (https://github.com/ChurchApps/FreeShow), licença GPL-3.0 (arquivo LICENSE).

Alterações (2026-12-07): nome, ícone e logo; pasta de dados própria; sem as chaves de API,
a estatística de uso e a atualização automática do FreeShow
(sem chaves próprias, Bíblia online, Pixabay e Unsplash dentro do app ficam desligados). Ver `rev/aplicar-marca.py`.

Alterações (2026-12-09):
- Gravação local: durante a transmissão, o app grava uma cópia em MP4 (12000 kbps) em Documentos/REV Media Studio/Gravações
  (`src/electron/streaming/`, `src/electron/capture/helpers/CaptureLifecycle.ts`).
- Serviços online do FreeShow desligados: controle remoto pela internet e "interações" (Firebase do FreeShow) ficam inativos;
  a dependência `firebase` foi removida. O controle pela rede local continua funcionando.
- Modelos de lower third da REV (letra e Bíblia) entram sozinhos em cada instalação nova (`src/electron/data/revDefaults.ts`).
- Fluxo de publicação próprio (`.github/workflows/release.yml`); sem assinatura digital da FreeShow.
