# AURA 音频资源

供 [音乐室](https://lilchineseproject.github.io/tools/music/)读取的原始音频文件。播放器页面、背景和频谱数据位于主站仓库。

- `media/audio/`：197 首游戏音频，保留原路径和文件名。
- `assets/10c.mp3`：试听曲。
- `manifest.json`：198 个文件的相对路径、字节数与 SHA-256，供部署核验。

新增或替换音频时，先更新本仓库并确认 GitHub Pages 已发布，再更新主站的 `catalog.js`。主站的发布脚本使用 `--audio-base-url https://lilchineseproject.github.io/lil-music-audio/`，不会把音频重新装入主站。
