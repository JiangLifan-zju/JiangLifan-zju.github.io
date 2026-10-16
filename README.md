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
3. 仅上传 **index.html、styles.css、main.js、.nojekyll 和 assets 文件夹**。维护文件 **README.md、content.json、build_site.py** 留在本地。也可使用另行提供的 **JiangLifan-zju.github.io-publish.zip** 发布包，解压后上传里面的全部内容。确保 **index.html 位于仓库根目录**，不要把外层 `JiangLifan-zju.github.io` 文件夹整体作为子目录上传。请检查 `assets/portrait.jpg` 以及 `assets/papers/` 下的六张图片均已上传。
4. 进入 **Settings → Pages**，在 **Build and deployment** 中将 Source 设置为 **Deploy from a branch**。
5. Branch 选择 **main**，文件夹选择 **/(root)**，点击 **Save**。
6. 等待 GitHub 显示部署成功；网站地址为 **https://jianglifan-zju.github.io/**。可在仓库 **Actions** 中查看部署状态。

如果网页上传时没有包含隐藏文件 `.nojekyll`，可以在 GitHub 中用 **Add file → Create new file** 新建一个内容为空的 `.nojekyll` 文件并提交。

官方说明：[GitHub Pages 快速入门](https://docs.github.com/en/pages/quickstart)。

### 仓库与网页的可见性

公开仓库的全部文件与提交历史都能被他人查看。GitHub Free 的 Pages 需要公开仓库；个人 GitHub Pro 支持从私有仓库发布公开网页。若想隐藏仓库，请先确认账号计划支持私有仓库的 Pages。即使仓库私有，公开网页用到的 HTML、CSS、JavaScript 与图片仍可被访问者下载。详见 [GitHub Pages 支持的账户计划](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)。

删除公开仓库中的维护文件不会清除历史提交；发布包的作用是让后续部署仅包含网页所需文件。

## 后续更新内容

内容集中存放在 `content.json`。修改后，在本文件夹运行：

```powershell
python build_site.py
```

该脚本仅使用 Python 标准库，重新生成静态 `index.html`。随后把更改后的 `content.json`、`index.html` 和新增图片上传到 GitHub。GitHub Pages 会自动更新。

- **个人信息**：修改 `name`、`chinese_name`、`email`、`role`、`affiliation`、`bio`、`research`。`name` 保留英文姓名用于论文作者高亮，`chinese_name` 显示中文姓名。
- **学术主页**：修改 `scholar`，当前链接为 `https://scholar.google.com/citations?user=CHuMUyEAAAAJ&hl=en`。
- **照片**：替换 `assets/portrait.jpg`；显示范围在 `styles.css` 的 `.portrait` 中调整。
- **论文**：修改 `publications`。`status` 可选 `accepted`（已录用）、`published`（已发表）、`review`（投稿中）。图片默认使用 `assets/papers/<id>.webp`，也可用 `figure` 字段指定图片路径，用 `figure_label` 的 `en` / `zh` 字段注明流程图名称与图号。更新论文数量时也请调整 `build_site.py` 中筛选按钮的数字。
- **论文评级**：`ranking` 字段可填写 `CCF-A`、`JCR Q1` 等标签；没有评级时可以省略。
- **作者链接**：`authors` 数组按论文作者顺序填写；`author_profiles` 用作者姓名映射其主页链接。
- **链接**：在论文的 `links` 中添加 Paper、Code、Project 链接。未公开的稿件当前只展示简介与截图。
- **项目 / 教育 / 荣誉**：修改 `projects`、`education`、`awards`。
- **语言**：文本使用 `en` / `zh` 字段。英文为初次访问的默认语言；用户选择会保存在本地。`?lang=zh` 可直接打开中文版，`?lang=en` 可直接打开英文版。
- **更新日期**：修改 `updated`。

也可以直接修改 `index.html`，但下次运行 `build_site.py` 会覆盖直接编辑的 HTML，建议优先修改 `content.json`。

## 内容核对记录

- 博士：2025 年入学，目前在读；学校为浙江大学计算机科学与技术学院。
- SNR-Edit：按本人提供的信息标为 **ACM MM 2026 · Accepted**。代码地址已按当前公开 GitHub 仓库名称更新。
- MagicID：**ICCV 2025**；作者及共同第一作者标记来自论文原文。
- VidSketch：按本人确认标为 **Neural Networks 2026**。本人于 2026-10-16 确认是独立第一作者，已移除共同第一作者标记。展示图及作者顺序来自所提供的 PDF；Paper 链接为该工作的 arXiv 预印本。
- ConsistencyTrack：正式卷期为 **Pattern Recognition 171 (2026), 112225**；2025 年在线发表。主页按正式卷期标为 2026。
- WorldWeave / One Evaluation Is Enough：标为 **ICLR 2027 · Under review**；完整作者顺序及 OpenReview 个人主页由本人提供。WorldWeave 中 Lifan Jiang 按本人确认添加共同第一作者标记；其余作者不推断贡献标记。One Evaluation Is Enough 的论文链接为本人提供的 OpenReview 页面。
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

## 账号改名后的本地路径

本地源码文件夹仍保留原位置 `outputs/Tankowa.github.io`，不需要为了账号改名而移动文件。网站仓库名称为 `JiangLifan-zju.github.io`，个人网站地址为 `https://jianglifan-zju.github.io/`，展示 README 仓库为 `JiangLifan-zju/JiangLifan-zju`。

## 2026-10-16 内容更正

- 蚂蚁集团实习：2026 年 4 月至今。
- 浙江大学博士导师：Deng Cai；硕士阶段导师：Boxi Wu。
- 计划于 2027 年 3 月赴南洋理工大学计算与数据科学学院访问，访问导师 Dacheng Tao。此经历明确标记为计划，未写为已开始。
