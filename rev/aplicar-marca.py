"""Aplica a marca REV Media Studio sobre o FreeShow 1.6.7 (GPL-3.0).
Rode uma vez, na raiz do repositório, em cima do código original."""
import shutil, subprocess, re
from pathlib import Path

MARCA = Path.home() / "dev/rev-media-studio/design/logo-studio"
NOME = "REV Media Studio"
FUNDO = "0x1C1714"

def troca(arquivo, antes, depois, vezes=1):
    f = Path(arquivo); t = f.read_text()
    assert t.count(antes) >= 1, f"{arquivo}: não achei {antes!r}"
    f.write_text(t.replace(antes, depois, vezes))

def roda(*a): subprocess.run(a, check=True, capture_output=True)

# imagens
shutil.copy(MARCA / "icone.svg", "public/import-logos/rev-icone.svg")
shutil.copy(MARCA / "horizontal-negativo.svg", "public/import-logos/rev-horizontal.svg")
for destino, lado in [("public/icon.png", 512), ("public/512x512.png", 512)]:
    roda("sips", "-z", str(lado), str(lado), str(MARCA / "icone.png"), "--out", destino)
iconset = Path("rev/icon.iconset"); iconset.mkdir(exist_ok=True)
for n in (16, 32, 128, 256, 512):
    for escala, sufixo in [(1, ""), (2, "@2x")]:
        roda("sips", "-z", str(n*escala), str(n*escala), str(MARCA / "icone.png"), "--out", str(iconset / f"icon_{n}x{n}{sufixo}.png"))
roda("iconutil", "-c", "icns", str(iconset), "-o", "public/icon.icns")
shutil.rmtree(iconset)
roda("ffmpeg", "-v", "error", "-y", "-i", str(MARCA / "icone.png"), "-vf", "scale=256:256", "public/icon.ico")
roda("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color={FUNDO}:s=604x800", "-i", str(MARCA / "icone.png"),
     "-filter_complex", "[1]scale=300:300[i];[0][i]overlay=(W-w)/2:(H-h)/2", "-frames:v", "1", "rev/startup.png")
roda("cwebp", "-quiet", "-q", "92", "rev/startup.png", "-o", "public/assets/startup.webp")
Path("rev/startup.png").unlink()

# nome do programa (pasta de dados própria: não mistura com um FreeShow já instalado)
troca("package.json", '"name": "freeshow",', f'"name": "rev-media-studio",\n    "productName": "{NOME}",')
troca("package.json", '"description": "Show song lyrics and more for free!",', '"description": "REV Media Studio, versão modificada do FreeShow (GPL-3.0)",')
b = "config/building/electron-builder.yaml"
troca(b, "appId: app.freeshow", "appId: br.com.revchurch.mediastudio")
troca(b, "productName: FreeShow", f"productName: {NOME}")
troca(b, "artifactName: FreeShow-${version}-${arch}.${ext}", "artifactName: REV-Media-Studio-${version}-${arch}.${ext}")
troca(b, "afterSign: scripts/macos/notarize.js\n", "# REV: sem notarização da Apple por enquanto\n")
troca("src/electron/utils/files.ts", 'const appFolderName = "FreeShow"', f'const appFolderName = "{NOME}"')
troca("src/electron/data/store.ts", 'path.join(downloadsPath, "FreeShow")', f'path.join(downloadsPath, "{NOME}")')
troca("src/electron/ndi/NdiSender.ts", "`FreeShow NDI$", f"`{NOME} NDI$")
troca("src/electron/omt/OmtSender.ts", "`FreeShow OMT$", f"`{NOME} OMT$")
troca("public/index.html", "<title>FreeShow</title>", f"<title>{NOME}</title>")
troca("public/loading.html", "<h1>FreeShow</h1>", f"<h1>{NOME}</h1>")

# logo nas telas
troca("src/frontend/components/main/Top.svelte",
      '<h1 style="align-self: center;width: 100%;padding: 0px 10px;text-align: center;font-size: 1.8em;">FreeShow</h1>',
      '<img style="align-self: center;height: 38px;margin: 0 auto;" src="./import-logos/rev-horizontal.svg" alt="REV Media Studio" draggable={false} />')
troca("src/frontend/components/main/Splash.svelte", "<h1>FreeShow</h1>",
      '<img style="height: 90px;" src="./import-logos/rev-horizontal.svg" alt="REV Media Studio" draggable={false} />')
a = "src/frontend/components/main/popups/About.svelte"
troca(a, 'src="./import-logos/freeshow.webp" alt="FreeShow-logo"', 'src="./import-logos/rev-icone.svg" alt="REV Media Studio"')
troca(a, 'font-size: 1.7em;">FreeShow</h1>', f'font-size: 1.7em;">{NOME}</h1>')
t = Path(a).read_text()
t, n = re.subn(r'\n        <MaterialButton variant="outlined"[^\n]*update_manager[\s\S]*?</MaterialButton>', "", t)
assert n == 1; Path(a).write_text(t)
troca(a, '<hr />\n\n<div class="main">',
      '<hr />\n\n<p style="text-align: center;font-size: 0.85em;margin: 8px 0;">\n    Versão modificada do <Link url="https://github.com/ChurchApps/FreeShow">FreeShow</Link> 1.6.7. Copyright © ChurchApps e colaboradores.<br />\n    Software livre: pode ser redistribuído sob a <Link url="https://www.gnu.org/licenses/gpl-3.0.html">GPL-3.0</Link>, sem nenhuma garantia.<br />\n    Marca e ajustes REV: dezembro de 2026.\n</p>\n\n<div class="main">')
for f in ["src/server/stage/App.svelte", "src/server/remote/components/Auth.svelte"]:
    troca(f, "public/import-logos/freeshow.webp", "public/import-logos/rev-icone.svg")

# não usar as chaves nem a estatística do FreeShow, e não "atualizar" de volta para ele
troca("src/electron/utils/keys.ts", "export function getKey(type: string) {", 'export function getKey(type: string) {\n    // REV: as chaves originais são de uso exclusivo do FreeShow\n    return ""\n}\n\nfunction unusedKey(type: string) {')
k = Path("src/electron/utils/keys.ts"); k.write_text(k.read_text().split("function unusedKey")[0].replace("// you could easily find the keys, but please don't do that, thanks! :)\n", "").replace("getKey(type: string)", "getKey(_type: string)"))
Path("src/frontend/utils/analytics.ts").write_text('// REV Media Studio: sem coleta de estatísticas.\nexport function startTracking() {}\nexport function trackScriptureUsage(_translationName: string, _apiId: string | null, _verseRef: string) {}\n')
Path("src/frontend/values/keys.ts").write_text('// REV: as chaves originais são de uso exclusivo do FreeShow. Sem chave própria, a Bíblia online,\n// o Pixabay e o Unsplash dentro do app ficam desligados.\nexport function getKey(_type: string) {\n    return ""\n}\n')
troca("src/electron/utils/updater.ts", "if (!isProd) return", "return // REV: sem atualização automática (traria o FreeShow original)\n    if (!isProd) return")
troca("src/frontend/utils/checkForUpdates.ts", "export function checkForUpdates(currentVersion: string) {", "export function checkForUpdates(currentVersion: string) {\n    return // REV: sem aviso de atualização do FreeShow\n")

Path("MODIFICACOES-REV.md").write_text("""# REV Media Studio

Versão modificada do FreeShow 1.6.7 (https://github.com/ChurchApps/FreeShow), licença GPL-3.0 (arquivo LICENSE).

Alterações (2026-12-07): nome, ícone e logo; pasta de dados própria; sem as chaves de API,
a estatística de uso e a atualização automática do FreeShow
(sem chaves próprias, Bíblia online, Pixabay e Unsplash dentro do app ficam desligados). Ver `rev/aplicar-marca.py`.
""")
print("marca aplicada")
