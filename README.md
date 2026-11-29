# AURA 音频资源

供 [音乐室](https://lilchineseproject.github.io/tools/music/)读取的原始音频、背景和频谱文件。播放器页面位于主站仓库。

- `media/audio/`：197 首游戏音频，保留原路径和文件名。
- `assets/10c.mp3`：试听曲。
- `media/backgrounds/`、`assets/*.webp`：歌曲背景与封面。
- `spectra/`、`sample-spectrum.js`：按曲目加载的可视化频谱。
- `manifest.json`：文件的相对路径、字节数与 SHA-256，供部署核验。使用 `python update_manifest.py` 更新。

新增或替换资源时，先更新本仓库并确认 GitHub Pages 已发布，再更新主站的 `catalog.js`。主站的发布脚本使用 `--audio-base-url` 和 `--asset-base-url` 指向本仓库，不会把音频、背景和频谱重新装入主站。
