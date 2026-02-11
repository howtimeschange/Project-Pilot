# Project Pilot 🚀

> 专业项目管理 Skill for Kimi Code CLI
> 
> 让 AI 成为您的项目管理助手，确保大型项目按时、按质、按量完成

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)

## ✨ 特性

Project Pilot 将 Teambition 和 Jira 的项目管理机制引入 AI 辅助开发：

- 📊 **项目仪表板** - 实时可视化项目进度
- 🎯 **里程碑管理** - 清晰的 DoD 和验收标准
- ✅ **质量门** - 确保每个交付物都符合标准
- 🔍 **偏差检测** - 自动发现进度延迟和范围蔓延
- 📝 **会话记录** - 完整的开发历史可追溯

## 🚀 快速开始

### 安装

```bash
# 下载 skill 文件
wget https://github.com/howtimeschange/Project-Pilot/releases/download/v1.0.0/project-pilot.skill

# 安装到 Kimi Code CLI
# 将 .skill 文件放到 ~/.kimi/skills/ 目录
mkdir -p ~/.kimi/skills
cp project-pilot.skill ~/.kimi/skills/
```

### 使用

在 Kimi Code CLI 中：

```
用户: 使用 Project Pilot 管理我的项目

AI:  1. 检查 .project-pilot/ 目录
     2. 初始化项目结构
     3. 引导定义项目参数
     4. 显示项目仪表板
```

## 📋 核心功能

### 1. 项目初始化
```
用户: 使用 Project Pilot 管理 Honolulu 项目

AI: 创建项目结构...
    - .project-pilot/project.json
    - .project-pilot/milestones/
    - .project-pilot/sessions/
    - .project-pilot/checkpoints/
```

### 2. 里程碑管理
每个里程碑包含：
- **定义完成 (DoD)** - 明确的完成条件
- **验收标准** - 可测试的验收项
- **质量门** - 必须通过的质量检查
- **风险跟踪** - 风险管理

### 3. 检查点机制
- **开始检查** - 目标清晰、资源就绪
- **进度检查** - 每完成一个任务
- **偏差检查** - 范围蔓延检测
- **完成检查** - 交付物完整

### 4. 项目仪表板
```
╔════════════════════════════════════════════════╗
║    🚀 Honolulu Trinity Fusion - 项目仪表板      ║
╠════════════════════════════════════════════════╣
║  📊 整体进度: [████████░░░░░░░░░░░░░░░░] 35%  ║
║  🎯 当前里程碑: M001 - Web UI 修复              ║
║     进度: [██████████████░░░░░░] 75%           ║
╚════════════════════════════════════════════════╝
```

## 📁 项目结构

```
.project-pilot/
├── project.json              # 项目主配置
├── milestones/               # 里程碑记录
│   ├── m-001.json
│   └── ...
├── sessions/                 # 执行会话记录
│   └── session-20260211-001.json
├── checkpoints/              # 检查点记录
└── quality-reports/          # 质量报告
```

## 🛠️ 技术栈

- **Python 3.11+** - 核心脚本
- **JSON** - 项目状态存储
- **ASCII Art** - 仪表板可视化

## 📚 文件说明

| 文件 | 说明 |
|------|------|
| `SKILL.md` | Skill 核心文档 |
| `QUICKSTART.md` | 快速入门指南 |
| `scripts/project_manager.py` | 项目管理核心脚本 |
| `scripts/init_project.py` | 项目初始化脚本 |
| `scripts/show_dashboard.py` | 仪表板显示脚本 |
| `references/best-practices.md` | 项目管理最佳实践 |
| `references/example-honolulu-trinity.md` | 示例项目计划 |
| `assets/project-template.json` | 项目模板 |
| `assets/milestone-template.json` | 里程碑模板 |

## 🎯 使用场景

### 场景 1: AI 辅助开发大型项目
```
用户: 使用 Project Pilot 管理 Honolulu 的三项目融合开发

AI: [初始化项目]
    [创建 14 个里程碑]
    [显示项目仪表板]
    
    让我们开始 Phase 1 - 开箱即用！
```

### 场景 2: 每日站会
```
用户: 开始今日站会

AI: 昨天完成了什么？
   今天计划做什么？
   有什么阻碍？
   
   [更新项目状态]
```

### 场景 3: 里程碑验收
```
用户: M001 完成了

AI: 检查 DoD...
   检查验收标准...
   质量门检查...
   
   🎉 里程碑 M001 验收通过！
```

## 📝 最佳实践

1. **小步快跑** - 每个 session 聚焦 1-3 个任务
2. **及时记录** - 完成任务后立即更新状态
3. **直面偏差** - 发现偏差立即标记
4. **质量优先** - 不通过质量门不进入下一阶段
5. **每日站会** - 保持节奏，及时同步

## 🤝 贡献

欢迎提交 Issue 和 PR！

## 📄 许可证

MIT License

---

**Project Pilot** - 让每一个项目都按时、按质、按量完成 🚀
