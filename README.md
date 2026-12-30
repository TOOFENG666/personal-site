# too 的技术笔记

静态博客：文章是 `posts/` 下的 Markdown，`build.py` 生成 `dist/`。

## 本地构建

```bash
python3 build.py
```

## 部署到 Cloudflare Pages

1. 把本目录推到 GitHub 仓库（公开或私有均可）。
2. Cloudflare 控制台 → Workers & Pages → Create → Pages → Connect to Git，选该仓库。
3. 构建设置：Build command 填 `python3 build.py`，Build output directory 填 `dist`。
4. 部署后得到 `*.pages.dev` 地址；以后推送文章自动重新发布。

## 写新文章

在 `posts/` 新建 `slug.md`，文件头写 title/date/category/summary，正文 Markdown。
图片放 `static/` 后用 `/文件名` 引用；小附件放 `downloads/`，大文件用 GitHub Releases 链接。

线上地址：https://too-blog.toofeng.workers.dev
