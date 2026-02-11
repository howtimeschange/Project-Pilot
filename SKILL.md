---
name: project-pilot
description: Professional project management skill inspired by Teambition and Jira. Manages large-scale projects with local project plans, milestone tracking, progress updates, and quality assurance. Use when working on multi-phase projects, complex feature development, or any task requiring structured execution with clear milestones and deliverables. Automatically tracks progress, detects deviations, and ensures output quality through checkpoints.
---

# Project Pilot - 专业项目管理 Skill

## 核心理念

Project Pilot 将 Teambition 和 Jira 的项目管理机制引入 AI 辅助开发，确保大型项目：
- **不跑偏**: 通过里程碑和检查点保持方向
- **可追溯**: 本地化的项目计划记录所有进度
- **高质量**: 每个阶段都有明确的验收标准和质量检查
- **可预测**: 清晰的路线图让项目进度一目了然

## 项目状态文件

Project Pilot 在项目根目录创建 `.project-pilot/` 存储所有项目状态：

```
.project-pilot/
├── project.json          # 项目主配置
├── milestones/           # 里程碑记录
│   ├── milestone-001.json
│   └── milestone-002.json
├── sessions/             # 执行会话记录
│   ├── session-20260211-001.json
│   └── session-20260211-002.json
├── checkpoints/          # 检查点记录
│   └── checkpoint-*.json
└── quality-reports/      # 质量报告
    └── report-*.json
```

## 工作流程

### 1. 项目初始化

首次使用时创建项目计划：

```
用户: "使用 Project Pilot 管理 Honolulu 的三项目融合开发"

AI: 
1. 检查 .project-pilot/project.json 是否存在
2. 如不存在，创建项目结构
3. 引导用户定义项目参数
```

**project.json 结构**:
```json
{
  "name": "Honolulu Trinity Fusion",
  "version": "0.5.0",
  "start_date": "2026-02-11",
  "target_date": "2026-04-15",
  "status": "active",
  "phases": [
    {
      "id": "phase-1",
      "name": "开箱即用",
      "status": "in_progress",
      "start_date": "2026-02-11",
      "target_date": "2026-02-25",
      "milestones": ["m-001", "m-002"]
    }
  ],
  "current_milestone": "m-001",
  "quality_gates": ["code_review", "test_coverage", "docs_complete"]
}
```

### 2. 里程碑定义

每个里程碑包含：

```json
{
  "id": "m-001",
  "name": "Web UI 修复完成",
  "phase": "phase-1",
  "status": "in_progress",
  "definition_of_done": [
    "Web UI 新界面正确显示",
    "三栏布局正常工作",
    "组件代码与桌面端统一"
  ],
  "acceptance_criteria": [
    "Chrome/Firefox/Safari 测试通过",
    "移动端响应式正常",
    "无控制台报错"
  ],
  "deliverables": [
    "packages/web/src/App.tsx",
    "packages/web/src/components/"
  ],
  "estimated_hours": 8,
  "actual_hours": 0,
  "risks": ["组件差异可能较大"],
  "dependencies": []
}
```

### 3. 执行会话

每次 AI 协助开发时创建会话记录：

```json
{
  "session_id": "session-20260211-001",
  "date": "2026-02-11",
  "milestone": "m-001",
  "objective": "修复 Web UI 显示问题",
  "planned_tasks": [
    "检查 Web UI 和桌面端组件差异",
    "修复显示问题",
    "统一组件代码"
  ],
  "completed_tasks": [],
  "blockers": [],
  "output_files": [],
  "quality_check": {
    "code_review": false,
    "test_pass": false,
    "docs_update": false
  },
  "next_session_plan": ""
}
```

### 4. 检查点机制

关键节点自动创建检查点：

| 检查点类型 | 触发时机 | 检查内容 |
|-----------|---------|---------|
| **开始检查** | 会话开始时 | 目标清晰、资源就绪、依赖满足 |
| **进度检查** | 每完成一个任务 | 是否符合 DoD、质量达标 |
| **偏差检查** | 发现范围蔓延时 | 是否超出里程碑边界 |
| **完成检查** | 会话结束时 | 交付物完整、文档更新、下一 步明确 |

### 5. 质量门

每个里程碑必须通过质量门：

```yaml
quality_gates:
  code_review:
    - 代码风格一致
    - 无 console.log
    - 错误处理完善
    - 注释清晰
  
  test_coverage:
    - 新增功能有测试
    - 核心路径覆盖 > 70%
    - 集成测试通过
  
  docs_complete:
    - API 文档更新
    - README 更新
    - 变更日志记录
  
  acceptance_criteria:
    - 所有验收标准满足
    - 手动测试通过
    - 跨浏览器测试通过
```

## 使用流程

### 首次启动项目

```
用户: "使用 Project Pilot 管理 XXX 项目"

AI 执行:
1. 检查 .project-pilot/ 是否存在
2. 如不存在:
   a. 创建目录结构
   b. 询问项目基本信息:
      - 项目名称
      - 目标版本
      - 目标日期
      - 主要阶段
   c. 创建 project.json
3. 读取现有项目计划
4. 显示当前状态仪表板
```

### 每次执行时的标准流程

```
1. 【开始阶段】
   a. 读取 .project-pilot/project.json
   b. 识别当前里程碑
   c. 创建新的 session 记录
   d. 【检查点】开始检查

2. 【计划阶段】
   a. 基于当前里程碑规划本次任务
   b. 确认资源可用性
   c. 识别潜在风险

3. 【执行阶段】
   a. 按计划执行任务
   b. 每完成一个任务更新 session
   c. 【检查点】进度检查

4. 【收尾阶段】
   a. 更新 session 记录
   b. 更新 milestone 进度
   c. 运行质量检查
   d. 【检查点】完成检查
   e. 生成会话报告
   f. 规划下次会话

5. 【报告阶段】
   a. 显示本次执行摘要
   b. 更新项目仪表板
   c. 提醒即将到来的里程碑
```

## 项目仪表板

每次执行后显示：

```
╔════════════════════════════════════════════════════════════════╗
║              🚀 Honolulu Trinity Fusion - 项目仪表板            ║
╠════════════════════════════════════════════════════════════════╣
║                                                                 ║
║  整体进度: [████████░░░░░░░░░░░░░░░░] 35%                      ║
║                                                                 ║
║  📍 当前阶段: Phase 1 - 开箱即用 (Week 2)                       ║
║     阶段进度: [████████████░░░░░░░░] 60%                        ║
║                                                                 ║
║  🎯 当前里程碑: M001 - Web UI 修复                               ║
║     状态: 🟡 进行中 (预计剩余 4 小时)                            ║
║     完成度: [██████████████░░░░░░] 75%                          ║
║                                                                 ║
║  ✅ 已完成:                                                      ║
║     • 检查组件差异                                              ║
║     • 修复显示问题                                              ║
║                                                                 ║
║  ⏳ 待完成:                                                      ║
║     • 统一组件代码                                              ║
║     • 跨浏览器测试                                              ║
║                                                                 ║
║  ⚠️  风险:                                                       ║
║     • 组件差异较大，可能需要更多时间                             ║
║                                                                 ║
╠════════════════════════════════════════════════════════════════╣
║  📅  upcoming:                                                   ║
║     M002 - Ollama 支持 (2 天后)                                  ║
║     Phase 2 - 研究模式 (1 周后)                                  ║
╚════════════════════════════════════════════════════════════════╝
```

## 偏差检测与纠正

### 偏差类型

| 类型 | 检测方式 | 纠正措施 |
|-----|---------|---------|
| **范围蔓延** | 任务超出 milestone 定义 | 标记为新需求，创建新 milestone |
| **进度延迟** | 实际耗时 > 预估 150% | 重新估算，调整计划，或拆分任务 |
| **质量下降** | 未通过质量门 | 返回修复，不允许进入下一阶段 |
| **方向偏离** | 交付物与目标不符 | 回顾目标，重新对齐 |

### 自动干预

当检测到以下情况时触发干预：
- 连续 3 个 session 未完成计划任务
- 单个任务耗时超过预估 200%
- 质量门连续 2 次未通过
- 里程碑延迟超过 3 天

## 质量保证清单

### 代码质量

- [ ] 代码风格一致（符合项目规范）
- [ ] 无调试代码（console.log, debugger）
- [ ] 错误处理完善（try-catch, 错误提示）
- [ ] 命名清晰（变量、函数、文件）
- [ ] 注释充分（复杂逻辑说明）
- [ ] 无硬编码（配置化）

### 测试质量

- [ ] 新增功能有单元测试
- [ ] 关键路径有集成测试
- [ ] 测试覆盖率 > 70%
- [ ] 所有测试通过

### 文档质量

- [ ] README 更新
- [ ] API 文档更新
- [ ] 变更日志记录
- [ ] 注释清晰完整

### 用户体验

- [ ] 错误提示友好
- [ ] 操作流程清晰
- [ ] 响应时间可接受
- [ ] 边界情况处理

## 与用户的交互模式

### 每日站会模式

```
AI: "今天是 2026-02-12，让我们开始今日站会"

1. 回顾昨日:
   - 昨天完成了什么？
   - 遇到什么问题？

2. 计划今日:
   - 今天计划做什么？
   - 预计完成哪些任务？

3. 识别阻碍:
   - 有什么阻碍需要解决？
   - 需要什么资源支持？

4. 更新项目状态
```

### 里程碑评审模式

```
当 milestone 完成时:

AI: "🎉 里程碑 M001 即将完成！让我们进行评审"

1. 检查 DoD:
   - 逐项验证定义完成的条件

2. 验收测试:
   - 运行验收标准检查

3. 质量门检查:
   - 代码审查
   - 测试覆盖
   - 文档完整

4. 回顾总结:
   - 实际 vs 预估时间
   - 遇到的问题
   - 经验教训

5. 批准进入下一阶段
```

## 文件操作

### 读取项目状态

```python
# 使用 ReadFile 读取
project = read_json(".project-pilot/project.json")
milestone = read_json(f".project-pilot/milestones/{project['current_milestone']}.json")
```

### 更新项目状态

```python
# 使用 StrReplaceFile 更新
update_session(session_id, updates)
update_milestone(milestone_id, progress)
```

### 创建新记录

```python
# 使用 WriteFile 创建
create_session(session_data)
create_checkpoint(checkpoint_data)
```

## 最佳实践

1. **小步快跑**: 每个 session 聚焦 1-3 个任务，确保完成
2. **及时记录**: 完成任务后立即更新状态，不要累积
3. **直面偏差**: 发现偏差立即标记，不要掩盖
4. **质量优先**: 不通过质量门不允许进入下一阶段
5. **透明沟通**: 主动向用户汇报进度和风险

## 命令参考

| 命令 | 功能 |
|-----|-----|
| `初始化项目` | 创建新的项目计划 |
| `查看状态` | 显示项目仪表板 |
| `开始会话` | 开始新的执行会话 |
| `完成任务 <id>` | 标记任务完成 |
| `创建里程碑` | 添加新里程碑 |
| `更新进度` | 更新项目进度 |
| `质量检查` | 运行质量门检查 |
| `生成报告` | 生成项目报告 |

---

*Project Pilot 确保每一个大型项目都能按时、按质、按量完成。*
