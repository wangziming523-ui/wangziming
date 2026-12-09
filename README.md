# 辽宁中青旅大连总社 · 官网（GitHub Pages 版）

单文件静态站点：`index.html` 自带全部样式与交互，无需构建、无需依赖。

## 目录

- `index.html` — 站点入口（首页、线路、优势、流程、FAQ、联系，全部在这一页）
- `robots.txt` — 搜索引擎抓取规则
- `sitemap.xml` — 站点地图
- `.nojekyll` — 关闭 GitHub Pages 的 Jekyll 处理，避免误判

## 上传到 GitHub

1. 打开 https://github.com/wangziming523-ui/wangziming
2. 点 `Add file` → `Upload files`，把本目录四个文件一起拖进去
3. 提交（Commit changes）

## 开启 GitHub Pages

1. 仓库页 `Settings` → 左侧 `Pages`
2. `Source` 选 `Deploy from a branch`
3. `Branch` 选 `main`、目录选 `/ (root)`，保存
4. 等 1—2 分钟，访问 `https://wangziming523-ui.github.io/wangziming/`

## 待补充（上线前请填）

- 旅行社业务经营许可证号（页脚）
- ICP 备案号（如使用独立域名且在国内接入，需备案）
- 若用独立域名 `www.91ly.cn` 指向本项目，需要改 DNS 解析；该域名现由原建站平台托管，切换前先确认不影响在用的网站

## 修改提示

- 电话、地址、线路名称都在 `index.html` 内，直接搜索文字即可改
- 结构化数据（`application/ld+json`）里的公司信息要与页面文字保持一致，改了页面记得同步
- 若改用独立域名，把 `<link rel="canonical">`、`og:url`、`sitemap.xml` 里的 `https://www.91ly.cn/` 改成实际域名
