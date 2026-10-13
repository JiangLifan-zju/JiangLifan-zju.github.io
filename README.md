# Lifan Jiang — Personal Homepage

中英双语个人学术主页，适用于 GitHub Pages。无需 Node.js、npm 或任何前端构建工具。

## 本地查看

直接双击 `index.html` 即可查看，语言切换、论文筛选、搜索与图片放大均可使用。

也可在此文件夹运行：

```powershell
python -m http.server 8000
```

然后在浏览器打开 `http://localhost:8000`。

## 发布到 GitHub Pages（网页上传方式）

1. 登录 GitHub 的 **JiangLifan-zju** 账号，新建公开仓库 **JiangLifan-zju.github.io**。如果这个仓库已经存在，使用现有仓库。
2. 在仓库中选择 **Add file → Upload files**。
3. 上传本文件夹中的文件与 `assets` 文件夹，确保 **index.html 位于仓库根目录**，不要把外层 `JiangLifan-zju.github.io` 文件夹整体作为子目录上传。请检查 `assets/portrait.jpg` 以及 `assets/papers/` 下的六张图片均已上传。
4. 进入 **Settings → Pages**，在 **Build and deployment** 中将 Source 设置为 **Deploy from a branch**。
5. Branch 选择 **main**，文件夹选择 **/(root)**，点击 **Save**。
6. 等待 GitHub 显示部署成功；网站地址为 **https://jianglifan-zju.github.io/**。可在仓库 **Actions** 中查看部署状态。

如果网页上传时没有包含隐藏文件 `.nojekyll`，可以在 GitHub 中用 **Add file → Create new file** 新建一个内容为空的 `.nojekyll` 文件并提交。

官方说明：[GitHub Pages 快速入门](https://docs.github.com/en/pages/quickstart)。

## 后续更新内容

内容集中存放在 `content.json`。修改后，在本文件夹运行：

```powershell
python build_site.py
```

该脚本仅使用 Python 标准库，重新生成静态 `index.html`。随后把更改后的 `content.json`、`index.html` 和新增图片上传到 GitHub。GitHub Pages 会自动更新。

- **个人信息**：修改 `name`、`email`、`role`、`affiliation`、`bio`、`research`。
- **照片**：替换 `assets/portrait.jpg`；显示范围在 `styles.css` 的 `.portrait` 中调整。
- **论文**：修改 `publications`。`status` 可选 `accepted`（已录用）、`published`（已发表）、`review`（投稿中）。图片默认使用 `assets/papers/<id>.webp`，也可用 `figure` 字段指定图片路径，用 `figure_label` 的 `en` / `zh` 字段注明流程图名称与图号。更新论文数量时也请调整 `build_site.py` 中筛选按钮的数字。
- **论文评级**：`ranking` 字段可填写 `CCF-A`、`JCR Q1` 等标签；没有评级时可以省略。
- **链接**：在论文的 `links` 中添加 Paper、Code、Project 链接。未公开的稿件当前只展示简介与截图。
- **项目 / 教育 / 荣誉**：修改 `projects`、`education`、`awards`。
- **语言**：文本使用 `en` / `zh` 字段。英文为初次访问的默认语言；用户选择会保存在本地。`?lang=zh` 可直接打开中文版，`?lang=en` 可直接打开英文版。
- **更新日期**：修改 `updated`。

也可以直接修改 `index.html`，但下次运行 `build_site.py` 会覆盖直接编辑的 HTML，建议优先修改 `content.json`。

## 内容核对记录

- 博士：2025 年入学，目前在读；学校为浙江大学计算机科学与技术学院。
- SNR-Edit：按本人提供的信息标为 **ACM MM 2026 · Accepted**。代码地址已按当前公开 GitHub 仓库名称更新。
- MagicID：**ICCV 2025**；作者及共同第一作者标记来自论文原文。
- VidSketch：按本人确认标为 **Neural Networks 2026**。展示图及作者列表来自所提供的 PDF；Paper 链接为该工作的 arXiv 预印本。
- ConsistencyTrack：正式卷期为 **Pattern Recognition 171 (2026), 112225**；2025 年在线发表。主页按正式卷期标为 2026。
- WorldWeave / One Evaluation Is Enough：按提供的稿件标为 **ICLR 2027 · Under review**，没有推断匿名稿件的完整作者列表。
- 展示图：SNR-Edit 使用第 3 页 Figure 3 方法流程；MagicID 使用第 4 页 Figure 3 偏好数据构建流程；VidSketch 使用第 3 页 Figure 3 训练与推理流程；One Evaluation Is Enough 使用第 3 页 Figure 2 编辑原理示意图。
- 达迩文、蚂蚁项目及教育经历：根据本人简历整理。获奖名称由本人提供，未添加未知的获奖年份。

主页不包含申请简历全文；公开联系方式为本人指定的邮箱与 GitHub。

## 文件结构

```text
index.html          静态主页，可直接打开
styles.css          样式及手机适配
main.js             语言切换、搜索、筛选与图片放大
content.json        中英双语内容
build_site.py       从内容重新生成主页
assets/portrait.jpg 个人照片
assets/favicon.svg  网站图标
assets/papers/      六篇论文展示图
.nojekyll           GitHub Pages 静态网站标记
```

设计参考：https://burcywu.github.io/ 。页面代码为本次制作，使用本人提供的照片及论文素材。
