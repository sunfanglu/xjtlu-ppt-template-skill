# XJTLU Template Skill — 中文使用指南

[English](README.en.md) · [首页](README.md)

这个技能用于制作、修改和检查 XJTLU 风格的可编辑 PPT。它把模板、AI操作指引和小型检查脚本放在一起，**不是独立的自动排版软件**。真正制作 PPT 仍需要 Codex 或 ChatGPT 当前可用的演示文稿工具。

## 适合哪些任务

- 根据课程提纲、研究材料或报告生成新演示稿。
- 给已有 PPT 换成 XJTLU 风格，同时保留内容、图片、图表和备注。
- 只修改指定页面，保留其他页面及用户手工修改。
- 生成或核对讲者备注。
- 制作原生可编辑图表、表格和简单图解。
- 检查文字/备注是否丢失、图表工作簿是否变化，以及校徽与底条位置。

## 环境要求

| 功能 | 需要什么 |
|---|---|
| 制作和修改 PPT | 宿主有可用的演示文稿编辑/导出工具 |
| 工作区、审计、备注导出、来源记录 | Python 3.9+，只用标准库 |
| 本地渲染 | 已安装 LibreOffice（soffice）和 Poppler（pdftoppm） |
| 可选科研绘图 | 已有 Matplotlib 环境；不自动安装 |
| 学校品牌输出 | 有权使用的模板、校标、水印与图片 |

模板使用 Helvetica Neue 和 Hiragino Sans GB。其他设备可能替代字体，需要重新渲染。脚本不会安装字体或修改全局设置。

## 安装到 Codex

### 最方便：直接让 Codex 安装

复制下面这段话：

```text
请从 https://github.com/sunfanglu/xjtlu-ppt-template-skill 安装这个技能到我的个人 Codex skills 目录。
先检查是否已有同名技能；如果已有，先备份并保留定制，不要直接覆盖。
不要安装字体或可选依赖。安装后告诉我实际安装位置和素材是否齐全。
```

如果仓库是私有的，你需要先被授予仓库访问权限；知道链接不代表有权限。

### 手动安装

先克隆到临时目录，阅读文件，再把仓库内容复制到 `~/.codex/skills/xjtlu-template-skill/`，使 `SKILL.md` 直接位于该目录内。复制时不包含 `.git`。已有安装必须先备份，不能把新旧文件盲目合并。

首次安装命令见 [English guide](README.en.md#codex-manual-installation)。如果安装后暂时找不到技能，检查目录层级，再开新会话或重启应用。

## 在 ChatGPT 中使用

上传技能 ZIP 和需要制作/修改的材料，然后说：

```text
请解压技能包，先读取 SKILL.md 和 references/style-contract.md，
使用其中的 XJTLU 样式处理我的材料。
请使用本会话实际可用的演示稿工具；输出新的可编辑 PPTX，逐页渲染检查。
如果只能保存在线副本、不能导出文件，请明确说明，不要给不存在的下载链接。
```

上传 ZIP 不代表永久安装。新会话是否需要重新上传，取决于宿主的文件保留能力。没有文件执行或 PPTX 导出能力的会话，不能保证直接生成成品。

## 常用指令：复制后替换材料和页数即可

### 1. 新建演示稿

```text
使用 $xjtlu-template-skill，根据附件提纲制作8页16:9课程PPT，中英混排。
保留材料中的事实、数字、引用和必要限定，添加简洁的讲者备注。
图表尽量使用原生可编辑对象，测试数据明确标为虚构示例。
另存新的PPTX，逐页渲染检查后交付。
```

### 2. 给已有 PPT 换模板

```text
使用 $xjtlu-template-skill，把附件已有PPT改为XJTLU风格。
保留原稿内容、页序、图片、图表数据及工作簿、备注和现有比例。
仅调整应用模板所需的品牌与排版，保留文字和图表可编辑性。
另存新文件，不覆盖原稿；对比内容与备注，逐页渲染并说明无法保留的元素。
```

### 3. 只改几页

```text
使用 $xjtlu-template-skill，只修改最新附件的第3和5页。
其他页面及我的手工修改保持不变，不重写讲者备注。
另存新版本，检查修改页，并扫描其他页是否出现意外变化。
```

### 4. 增加备注

```text
使用 $xjtlu-template-skill，补充一份总时长5分钟的英文讲稿。
已有备注逐字保留，只给没有备注的页面新增内容。
讲稿写入原生备注，导出后再次读取核对。
```

### 5. 测试技能

```text
使用 $xjtlu-template-skill，制作4页16:9中英混排测试：
1页封面、1页章节、1页原生可编辑图表、1页图文。
数据标为虚构示例，输出PPTX并逐页检查。
```

## 当前固定风格

- 第一封面：上方校园照片，下方依次为居中标题、副标题/主讲人等信息、学校 logo。
- 完整学校/HSS logo 只出现在标题封面，其他页右下角放小校徽。
- 每页最右侧淡色 XJTLU 水印。
- 底部蓝紫渐变条 **18 磅高**，适合单行 **10 磅白字**；默认留空。
- 校徽底边与色条顶边至少 **9 磅间距**，不能重叠。
- 默认无页码、无左下角学院名称。
- 16:9和4:3使用同一视觉语言，修改已有稿时保持原尺寸。

10页模板只是版式菜单，不会强制所有成稿都做10页。精确规则见 [style-contract](references/style-contract.md)。

## 辅助脚本怎么用

从技能目录运行，路径有空格时用引号。下面的脚本用于准备与检查，**不会替代 AI/编辑工具自动写完整 PPT**。

| 脚本 | 用途 |
|---|---|
| `prepare_workspace.py` | 新建任务目录、复制源稿、建立内容基线；已有目录拒绝覆盖 |
| `deck_audit.py` | 按实际页序盘点/比对文字、备注、图片、表格、图表与工作簿 |
| `notes_export.py` | 只读导出备注到 Markdown/JSON，不写回 PPT |
| `style_guard.py` | 检查素材哈希与当前模板可识别的底条/校徽几何 |
| `render_deck.py` | 用已有 LibreOffice/pdftoppm 隔离渲染，不改原稿 |
| `source_log.py` | 记录已获取的来源、使用状态和素材哈希；不联网采集 |
| `plot_style.py` | 可选 Matplotlib 的 XJTLU 图表配色与输出辅助 |
| `inspect_pptx.py` | 兼容入口，内部调用新的审计器 |

例子：

```bash
python3 scripts/prepare_workspace.py "/path/新任务" --ratio 16x9 --profile teaching
python3 scripts/prepare_workspace.py "/path/修订任务" --source "/path/最新稿.pptx"
python3 scripts/deck_audit.py snapshot "/path/成稿.pptx" --output "/path/成稿审计.json"
python3 scripts/deck_audit.py compare "/path/修订任务/planning/baseline.json" "/path/成稿.pptx"
python3 scripts/notes_export.py "/path/成稿.pptx" "/path/讲者备注.md"
python3 scripts/style_guard.py --pptx "/path/成稿.pptx" --cover-slides 1
python3 scripts/render_deck.py "/path/成稿.pptx" "/path/全新预览目录"
python3 tests/test_functionality.py
```

比对退出码2表示“有差异待核对”，授权修改也会触发，不等于自动认定错误或语义漂移。自动渲染状态为 `rendered_not_visually_reviewed`，人工看过后才能记录视觉检查完成。

## 常见问题

| 问题 | 处理 |
|---|---|
| 找不到技能 | 检查 `~/.codex/skills/xjtlu-template-skill/SKILL.md`，新建会话/重启 |
| 缺少模板或素材 | 先读素材说明，提供有权使用的文件，保持包内相对路径 |
| 中文缺字 | 核对现有字体、记录替代并重新渲染；不静默安装字体 |
| 复制页面后标题挤成竖排 | 检查母版继承和标题框尺寸，显式恢复后重新渲染 |
| 比对报告变化很多 | 逐项区分授权排版/品牌修改与意外内容丢失，不关闭检查来凑“通过” |
| 在线有稿但没有下载文件 | 在线保存不等于PPTX导出；必须检查真实文件存在后再提供下载 |
| PowerPoint 打不开 | 保留原稿，回到最新基线检查关系和内嵌对象，另存副本后实机验证 |

## 保留工作和隐私

使用最新用户稿作为基线。工作区把源文件、审计、可选页面锁、修订记录和成稿分开。不要把学生资料、未公开研究、个人 PPT 或凭据提交进本仓库；可使用已忽略的 `workspaces/` 或单独私有目录。

图片仍是图片，不会因为放进 PPT 就变成原生图表。复杂外部科研图保留代码/数据；简单图表和图解优先原生对象。跨演示稿复制可能丢失继承的母版元素，必须检查实际目标页。

## 验证范围与许可

目前有11项行为测试和双比例渲染检查，四页中英测试覆盖了封面、章节、原生图表和图文。未认证所有 PowerPoint/ChatGPT 环境；动画、EMF/WMF、内嵌对象与字体需额外检查。初始测试环境缺少 Matplotlib，因此真实 Matplotlib 绘图未测。

这是个人项目，不是学校官方产品。代码许可与学校素材权限分开处理，见 [ASSET_NOTICE.md](ASSET_NOTICE.md)。未附通用开源许可证时，不代表自动授予无限制再分发许可。
