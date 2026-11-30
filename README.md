# Lifan Jiang — Personal Homepage

中英双语个人学术主页，适用于 GitHub Pages。无需 Node.js、npm 或任何前端构建工具。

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
