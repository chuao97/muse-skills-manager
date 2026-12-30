# Muse 技能与项目管理中心

一个盘点和管理 Muse 技能、项目、定时任务与全局规则的空间：顶部四数字一目了然，技能按使用情况分组，能收藏、归档、备注、分类，点开详情还能复制一句话调用方式。

| 首页 | 详情 | 列表 |
|---|---|---|
| ![首页](screenshots/home.png) | ![详情](screenshots/detail.png) | ![列表](screenshots/list.png) |

## 功能

- 盘点自装技能、系统技能（分开标）、项目、定时任务、全局规则；只读盘点，以实际调用记录为准
- 顶部四数字：技能总数、常用、闲置、疑似重复，点哪个只看哪一类
- 技能按常用 / 偶尔用 / 闲置分组，每张卡有中文大白话介绍、使用依据和一句建议
- 小分类标签一行横向滑动，空分类自动隐藏；详情里可自定义分类
- 星星收藏、垃圾桶归档（可恢复，已归档里再确认才真删）
- 特别提示可点 × 去掉，顶部数字同步更新
- 详情悬浮在屏幕正中间，一句话调用方式点一下复制，带个人备注
- 手机下拉刷新、电脑点小刷新图标，刷新秒级出结果；每天后台自动盘点
- 亮色樱花粉主题，手机电脑都好看
- 主体色固定：标题栏与页面底色一体不借色，详情打开不闪、展开只往下长

## 部署方法（推荐）

Muse 目前没有「一键导入源码部署空间」的功能，所以部署方式是让你的 Muse 照着这个仓库建：

1. 把这个仓库的链接发给你的 Muse
2. 说一句：**「按这个仓库部署」**
3. 你的 Muse 会读 `DEPLOY.md` 和 `SPEC.md`，照规格在你的 Muse 里建一个等价空间，数据盘点的是你自己的技能

不用自己想提示词，规格和参考源码都在仓库里。

## 本地预览参考实现

```bash
cd muse-skills-manager
python3 scripts/inventory.py --example   # 用假数据生成 src/data.json
python3 -m http.server 8000 --directory src
# 打开 http://localhost:8000
```

盘点你自己的技能目录：

```bash
python3 scripts/inventory.py --skills-dir ~/workspace/custom-skills --out src/data.json
```

## 隐私说明

- 仓库里只有源码、规格和明显是假的示例数据，没有任何人的技能清单、备注或账号信息
- 部署后，盘点数据只存在你自己的 Muse 环境里，不上传到这个仓库
- `data.json`（你的真实盘点结果）已被 `.gitignore` 忽略，不要提交它

## 仓库结构

- `DEPLOY.md` — 写给 Muse 看的部署说明
- `SPEC.md` — 完整规格，逐条可验收
- `src/` — 可运行的参考实现（单页前端）
- `scripts/inventory.py` — 盘点脚本，扫描技能目录生成 JSON
- `src/data.example.json` — 假数据示例

## License

MIT，见 [LICENSE](LICENSE)。
