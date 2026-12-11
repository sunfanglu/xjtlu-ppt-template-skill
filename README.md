# XJTLU Template Skill

**Create and safely revise editable XJTLU-style presentations.**  
**制作与保守修订可编辑的西交利物浦大学风格演示稿。**

[中文使用指南](README.zh-CN.md) · [English guide](README.en.md) · [Skill instructions](SKILL.md) · [Asset notice / 素材说明](ASSET_NOTICE.md)

A personal skill for Codex and file-capable ChatGPT sessions. It supports 16:9 / 4:3, Chinese–English layouts, speaker notes, native charts, and preservation checks. It is **not an official XJTLU release**, and the helper scripts are **not a standalone slide generator**.

适用于 Codex，以及具备文件处理和演示稿生成能力的 ChatGPT 会话。包含双比例、中英混排、讲者备注、原生图表和内容保留检查。**不是学校官方发布，也不是运行一个 Python 命令就自动生成 PPT 的软件。**

## Start / 开始使用

1. Read the [asset notice](ASSET_NOTICE.md) and confirm authorized asset access. / 先确认素材可用及使用权限。
2. Install with the [English instructions](README.en.md#installation) or [中文步骤](README.zh-CN.md#安装到-codex).
3. Attach your material and say / 上传材料并说：

```text
Use $xjtlu-template-skill to create a 16:9 presentation from my materials.
Keep the XJTLU style, use editable objects, render every page, and deliver a new PPTX.
```

```text
使用 $xjtlu-template-skill，把附件改成XJTLU模板风格。
保留内容、页序、图表、备注和现有比例；另存新的可编辑PPTX，渲染检查后交付。
```

## What is included / 包含什么

- Agent instructions and task-specific references / 技能指令与分场景说明。
- Standard-library Python tools for workspaces, auditing, notes, source records, and style checks / 标准库辅助脚本。
- A Mac-compatible LibreOffice rendering helper / Mac 可用的渲染辅助脚本。
- Authorized asset availability is described in [ASSET_NOTICE.md](ASSET_NOTICE.md); repository visibility does not itself grant asset rights.

## Validation / 验证

Eleven behavioral tests cover preservation checks, actual slide order, missing relationships, overwrite protection, source history, and style geometry. Both bundled ratios have been rendered. Native PowerPoint and cross-host ChatGPT behavior are not certified. Matplotlib is optional and not included.

11项行为测试覆盖保留检查、实际页序、关系缺失、拒绝覆盖、来源历史与样式几何；双比例已完成渲染。未认证所有 PowerPoint/ChatGPT 环境。Matplotlib 为可选依赖，不随仓库安装。

## Reference / 功能参考

Inspired by workflow ideas from [ACTAshui/sjtu-ppt-template-skill](https://github.com/ACTAshui/sjtu-ppt-template-skill), with independently written code/instructions and the user's own XJTLU design. See [provenance](references/upstream-review.md).
