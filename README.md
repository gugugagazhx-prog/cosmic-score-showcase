# 宇宙以万族为名 · Cosmic Score

**周浩轩原创互动科普作品｜4 分 14 秒**

> 它们活着，以不同的方式。各有语言，各有世界。

从电子跃迁的一束光，到星系在亿万年里的交错；从蜜蜂眼中的紫外纹路，到蝙蝠在回声里听见的山川。同一个宇宙，经由不同的感官，展开成不同的世界。

**[▶ 在线观看《宇宙以万族为名》](https://gugugagazhx-prog.github.io/cosmic-score-showcase/)** · **[☆ 在 GitHub 点 Star](https://github.com/gugugagazhx-prog/cosmic-score-showcase)**

![画面选帧：黑白两道笔迹在片尾相遇](cover.jpg)

## 把这个 Skill 用到你自己的歌

**[查看 compose-web-mv Skill](skills/compose-web-mv/SKILL.md)** · **[打开 12 秒示例《潮汐来信》](https://gugugagazhx-prog.github.io/cosmic-score-showcase/demo/chime.html)**

《宇宙以万族为名》是成片，**compose-web-mv** 是可复用的制作流程。比如把两个光点的相遇绑在唱到「相遇」的那一刻，观众即使拖回前一秒，亮光也不会提前出现。模板以音频为时钟，脚本会检查镜头是否有空档、重叠，或动作触发点是否越界，然后把音频和画面打包成一个离线 HTML。

克隆本仓库后，用 Python 3.10+ 运行（不需要安装第三方包）：

```sh
cd skills/compose-web-mv
python scripts/score.py init rehearsal
python scripts/score.py check rehearsal
python scripts/score.py build rehearsal -o rehearsal/show.html
```

打开 `rehearsal/show.html` 即可播放合成钟声与三个示例镜头。换成你有权使用的音轨后，在 `score.json` 写时间轴，在 `draw.js` 写画面。Skill 不会自动识别人声或生成分镜，唱词起音需人工标记或导入现有时码。想用 Codex 协助编排，可让它读取上面的 `SKILL.md`，然后给它你的音轨和歌词。

## 三个值得停下来的时刻

- **00:22** · 拖动三扇门，体验紫外视觉、回声定位和水流感知。
- **01:46** · 缪子的纵身一剑，把转瞬即逝的旅程画出来。
- **04:07** · 黑白两道笔迹在「共」字相遇。

建议戴耳机观看。用 Edge 或 Chrome 打开，点击播放；按 **P** 进入全屏。也可[下载单文件放映版](https://raw.githubusercontent.com/gugugagazhx-prog/cosmic-score-showcase/main/index.html)离线观看。

歌词、科普阐释和原版交互网页由周浩轩创作，本次分镜与视觉由周浩轩主导，Codex 辅助网页重制。歌曲含 AI 生成内容；画面以艺术化方式呈现科学概念。仓库提供放映成品和独立 Skill；Skill 示例使用合成钟声，不包含正片的原始制作工程。未另行授予正片原曲、歌词或素材的再使用许可。

如果这部作品让你看见了一个熟悉事物的另一面，欢迎点个 **Star**。
