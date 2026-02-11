#!/usr/bin/env python3
"""
Project Pilot 仪表板显示脚本
生成 ASCII 格式的项目仪表板
"""

import json
import sys
from pathlib import Path
from datetime import datetime


def load_project():
    """加载项目配置"""
    project_file = Path(".project-pilot/project.json")
    if not project_file.exists():
        return None
    with open(project_file, "r", encoding="utf-8") as f:
        return json.load(f)


def load_milestone(ms_id: str):
    """加载里程碑"""
    ms_file = Path(f".project-pilot/milestones/{ms_id}.json")
    if not ms_file.exists():
        return None
    with open(ms_file, "r", encoding="utf-8") as f:
        return json.load(f)


def calc_progress_bar(percentage: int, width: int = 30) -> str:
    """生成进度条"""
    filled = int(width * percentage / 100)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {percentage}%"


def get_status_icon(status: str) -> str:
    """获取状态图标"""
    icons = {
        "completed": "✅",
        "in_progress": "🟡",
        "pending": "⏳",
        "blocked": "🔴"
    }
    return icons.get(status, "⚪")


def show_dashboard():
    """显示项目仪表板"""
    project = load_project()
    if not project:
        print("❌ 未找到项目，请先运行 init_project.py 初始化")
        sys.exit(1)
    
    # 计算整体进度
    total_tasks = 0
    completed_tasks = 0
    milestones_data = []
    
    for phase in project["phases"]:
        for ms_id in phase.get("milestones", []):
            ms = load_milestone(ms_id)
            if ms:
                milestones_data.append((phase["name"], ms))
                total_tasks += ms.get("tasks_total", len(ms.get("definition_of_done", [])))
                completed_tasks += ms.get("tasks_completed", 0)
    
    overall_progress = int(completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    
    # 获取当前里程碑
    current_ms = None
    current_phase = None
    if project.get("current_milestone"):
        for phase_name, ms in milestones_data:
            if ms["id"] == project["current_milestone"]:
                current_ms = ms
                current_phase = phase_name
                break
    
    # 输出仪表板
    width = 70
    print("=" * width)
    print(f"{'🚀 ' + project['name'] + ' - 项目仪表板':^{width}}")
    print("=" * width)
    print()
    
    # 项目信息
    print(f"📋 项目信息")
    print(f"   目标版本: {project['version']}")
    print(f"   目标日期: {project['target_date']}")
    print(f"   项目状态: {project['status']}")
    print()
    
    # 整体进度
    print(f"📊 整体进度: {calc_progress_bar(overall_progress)}")
    print(f"   里程碑: {sum(1 for _, ms in milestones_data if ms['status'] == 'completed')}/{len(milestones_data)} 完成")
    print(f"   任务: {completed_tasks}/{total_tasks} 完成")
    print()
    
    # 当前里程碑
    if current_ms:
        ms_progress = int(current_ms.get("tasks_completed", 0) / current_ms.get("tasks_total", 1) * 100)
        print(f"🎯 当前里程碑: {current_ms['name']}")
        print(f"   所属阶段: {current_phase}")
        print(f"   状态: {get_status_icon(current_ms['status'])} {current_ms['status']}")
        print(f"   进度: {calc_progress_bar(ms_progress, 25)}")
        print(f"   预计耗时: {current_ms.get('estimated_hours', 0)} 小时")
        print(f"   实际耗时: {current_ms.get('actual_hours', 0)} 小时")
        
        # 显示 DoD 进度
        print(f"   完成条件:")
        for i, dod in enumerate(current_ms.get("definition_of_done", [])[:3], 1):
            print(f"      {i}. {dod[:40]}{'...' if len(dod) > 40 else ''}")
        print()
    
    # 阶段概览
    print(f"📅 阶段概览")
    for phase in project["phases"]:
        phase_ms = [ms for p, ms in milestones_data if p == phase["name"]]
        phase_completed = sum(1 for ms in phase_ms if ms["status"] == "completed")
        phase_total = len(phase_ms)
        phase_progress = int(phase_completed / phase_total * 100) if phase_total > 0 else 0
        
        icon = get_status_icon(phase["status"])
        print(f"   {icon} {phase['name'][:25]:25} {calc_progress_bar(phase_progress, 20)}")
    print()
    
    # 即将到来的里程碑
    pending_ms = [(p, ms) for p, ms in milestones_data if ms["status"] in ["pending", "in_progress"]]
    if pending_ms:
        print(f"⏳ 待完成里程碑 (前3个)")
        for phase_name, ms in pending_ms[:3]:
            icon = get_status_icon(ms["status"])
            print(f"   {icon} {ms['name'][:30]:30} ({phase_name[:15]})")
        print()
    
    # 会话统计
    sessions_dir = Path(".project-pilot/sessions")
    if sessions_dir.exists():
        session_files = list(sessions_dir.glob("*.json"))
        if session_files:
            recent = sorted(session_files, reverse=True)[:3]
            print(f"📝 最近会话 (共 {len(session_files)} 次)")
            for sf in recent:
                try:
                    with open(sf, "r", encoding="utf-8") as f:
                        session = json.load(f)
                    date = session.get("date", "未知")
                    obj = session.get("objective", "无目标")[:25]
                    completed = len(session.get("completed_tasks", []))
                    planned = len(session.get("planned_tasks", []))
                    print(f"   • {date}: {obj} ({completed}/{planned} 任务)")
                except:
                    pass
            print()
    
    # 质量门状态
    print(f"✅ 质量门")
    for gate in project.get("quality_gates", []):
        print(f"   ☐ {gate}")
    print()
    
    # 底部信息
    print("=" * width)
    print(f"💡 提示: 使用 '开始会话' 开始新的执行")
    print("=" * width)


def show_milestone(ms_id: str):
    """显示里程碑详情"""
    ms = load_milestone(ms_id)
    if not ms:
        print(f"❌ 未找到里程碑: {ms_id}")
        return
    
    width = 70
    print("=" * width)
    print(f"🎯 {ms['name']}")
    print("=" * width)
    print()
    
    print(f"ID: {ms['id']}")
    print(f"阶段: {ms['phase']}")
    print(f"状态: {get_status_icon(ms['status'])} {ms['status']}")
    print(f"优先级: {ms.get('priority', 'P1')}")
    print()
    
    # 时间
    if ms.get("start_date"):
        print(f"开始日期: {ms['start_date']}")
    if ms.get("completion_date"):
        print(f"完成日期: {ms['completion_date']}")
    print(f"预计耗时: {ms.get('estimated_hours', 0)} 小时")
    print(f"实际耗时: {ms.get('actual_hours', 0)} 小时")
    print()
    
    # 进度
    progress = int(ms.get("tasks_completed", 0) / ms.get("tasks_total", 1) * 100)
    print(f"进度: {calc_progress_bar(progress)}")
    print()
    
    # DoD
    print("定义完成 (DoD):")
    for i, dod in enumerate(ms.get("definition_of_done", []), 1):
        print(f"  {i}. {dod}")
    print()
    
    # 验收标准
    print("验收标准:")
    for i, ac in enumerate(ms.get("acceptance_criteria", []), 1):
        print(f"  {i}. {ac}")
    print()
    
    # 交付物
    print("交付物:")
    for i, d in enumerate(ms.get("deliverables", []), 1):
        print(f"  {i}. {d}")
    print()
    
    # 风险
    if ms.get("risks"):
        print("风险:")
        for risk in ms["risks"]:
            print(f"  • {risk.get('description', '未知风险')}")
            print(f"    影响: {risk.get('impact', '中')}, 概率: {risk.get('probability', '中')}")
        print()
    
    print("=" * width)


def show_help():
    """显示帮助"""
    print("""
Project Pilot 仪表板工具

用法:
  python show_dashboard.py           # 显示项目仪表板
  python show_dashboard.py milestone <id>  # 显示里程碑详情
  python show_dashboard.py help      # 显示帮助

示例:
  python show_dashboard.py
  python show_dashboard.py milestone phase-1-m001
    """)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        show_dashboard()
    elif sys.argv[1] == "milestone" and len(sys.argv) > 2:
        show_milestone(sys.argv[2])
    elif sys.argv[1] in ["help", "-h", "--help"]:
        show_help()
    else:
        print(f"未知命令: {sys.argv[1]}")
        show_help()
        sys.exit(1)
