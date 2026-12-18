#!/bin/bash
# 从 GitHub 拉取官网最新版本，覆盖到本文件夹
cd "$(dirname "$0")" || exit 1
TMP="/tmp/wangziming-site-$$.zip"
echo "正在从 GitHub 下载最新版本……"
curl -sL --max-time 120 -o "$TMP" "https://codeload.github.com/wangziming523-ui/wangziming/zip/refs/heads/main?t=$(date +%s)"
if [ ! -s "$TMP" ]; then
  echo "下载失败，请检查网络后重试。"
  read -r -p "按回车关闭…" _
  exit 1
fi
rm -rf /tmp/wangziming-main
unzip -oq "$TMP" -d /tmp >/dev/null 2>&1
cp -f /tmp/wangziming-main/index.html /tmp/wangziming-main/README.md /tmp/wangziming-main/robots.txt /tmp/wangziming-main/sitemap.xml . 2>/dev/null
cp -f /tmp/wangziming-main/.nojekyll . 2>/dev/null
cp -f /tmp/wangziming-main/LICENSE . 2>/dev/null
rm -f "$TMP"
echo "已更新完成，当前文件："
ls -l
read -r -p "按回车关闭…" _
