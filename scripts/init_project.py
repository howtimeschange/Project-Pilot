#!/usr/bin/env python3
"""
Project Pilot 项目初始化脚本
引导用户创建新的项目计划
"""

import json
import sys
from datetime import datetime, timedelta
from pathlib import Path


def prompt(message: str, default: str = "") -> str:
    """提示用户输入"""
    if default:
        message = f"{message} [{default}]: "
    else:
        message = f"{message}: "
    
    response = input(message).strip()
    return response if response else default


def prompt_yn(message: str, default: bool = True) -> bool:
    """提示用户是/否"""
    suffix = "Y/n" if default else "y/N"
    response = input(f"{message} [{suffix}]: ").strip().lower()
    
    if not response:
        return default
    return response in ["y", "yes"]


def prompt_list(message: str) -> list:
    """提示用户输入列表"""
    print(f"{message} (每行一个，空行结束):")
    items = []
    while True:
        item = input("  > ").strip()
        if not item:
            break
        items.append(item)
    return items


def generate_milestones(phase_id: str, phase_name: str, count: int = 2) -> list:
    """生成里程碑模板"""
    milestones = []
    
    for i in range(1, count + 1):
        ms_id = f"{phase_id}-m{i:03d}"
        print(f"\n--- 里程碑 {i}/{count} ---")
        
        name = prompt(f"{phase_name} - 里程碑 {i} 名称", f"里程碑 {i}")
        
        print("定义完成的条件 (每行一个，空行结束):")
        definition_of_done = []
        for j in range(1, 4):
            dod = prompt(f"  条件 {j}", f"完成任务 {j}")
            if dod:
                definition_of_done.append(dod)
        
        estimated = prompt("预计耗时(小时)", "16")
        
        milestone = {
            "id": ms_id,
            "name": name,
            "phase": phase_id,
            "status": "pending",
            "definition_of_done": definition_of_done,
            "acceptance_criteria": ["待定义"],
            "deliverables": ["待定义"],
            "estimated_hours": int(estimated),
            "actual_hours": 0,
            "risks": [],
            "dependencies": []
        }
        milestones.append(milestone)
    
    return milestones


def init_project_interactive():
    """交互式初始化项目"""
    print("=" * 60)
    print("🚀 Project Pilot - 项目初始化")
    print("=" * 60)
    print()
    
    # 基本信息
    print("📋 项目基本信息")
    print("-" * 40)
    
    name = prompt("项目名称")
    if not name:
        print("❌ 项目名称不能为空")
        sys.exit(1)
    
    version = prompt("目标版本", "1.0.0")
    description = prompt("项目描述", "")
    
    # 日期
    start_date = datetime.now()
    default_target = (start_date + timedelta(days=60)).strftime("%Y-%m-%d")
    target_date = prompt("目标完成日期", default_target)
    
    print()
    print("📅 阶段规划")
    print("-" * 40)
    
    phases = []
    phase_num = 1
    
    while True:
        print(f"\n--- 阶段 {phase_num} ---")
        
        phase_name = prompt(f"阶段 {phase_num} 名称", f"阶段 {phase_num}")
        if not phase_name:
            break
        
        phase_desc = prompt(f"阶段 {phase_num} 描述", "")
        
        ms_count = int(prompt("此阶段包含几个里程碑", "2"))
        
        phase_id = f"phase-{phase_num}"
        milestones = generate_milestones(phase_id, phase_name, ms_count)
        
        phase = {
            "id": phase_id,
            "name": phase_name,
            "description": phase_desc,
            "status": "pending",
            "milestones": [ms["id"] for ms in milestones],
            "milestone_details": milestones
        }
        phases.append(phase)
        
        if not prompt_yn("是否添加更多阶段?", phase_num < 3):
            break
        
        phase_num += 1
    
    # 创建项目配置
    project = {
        "name": name,
        "version": version,
        "description": description,
        "start_date": start_date.strftime("%Y-%m-%d"),
        "target_date": target_date,
        "status": "active",
        "phases": [
            {
                "id": p["id"],
                "name": p["name"],
                "description": p["description"],
                "status": p["status"],
                "milestones": p["milestones"]
            }
            for p in phases
        ],
        "current_milestone": None,
        "quality_gates": [
            "code_review",
            "test_coverage",
            "docs_complete",
            "acceptance_criteria"
        ],
        "total_sessions": 0,
        "completed_sessions": 0,
        "risks": [],
        "notes": ""
    }
    
    # 保存项目文件
    pilot_dir = Path(".project-pilot")
    pilot_dir.mkdir(exist_ok=True)
    (pilot_dir / "milestones").mkdir(exist_ok=True)
    (pilot_dir / "sessions").mkdir(exist_ok=True)
    (pilot_dir / "checkpoints").mkdir(exist_ok=True)
    (pilot_dir / "quality-reports").mkdir(exist_ok=True)
    
    with open(pilot_dir / "project.json", "w", encoding="utf-8") as f:
        json.dump(project, f, indent=2, ensure_ascii=False)
    
    # 保存里程碑文件
    for phase in phases:
        for ms in phase["milestone_details"]:
            with open(pilot_dir / "milestones" / f"{ms['id']}.json", "w", encoding="utf-8") as f:
                json.dump(ms, f, indent=2, ensure_ascii=False)
    
    print()
    print("=" * 60)
    print("✅ 项目初始化完成!")
    print("=" * 60)
    print()
    print(f"项目名称: {name}")
    print(f"目标版本: {version}")
    print(f"目标日期: {target_date}")
    print(f"阶段数量: {len(phases)}")
    print()
    print("项目文件已创建:")
    print(f"  - .project-pilot/project.json")
    print(f"  - .project-pilot/milestones/ (共 {sum(len(p['milestone_details']) for p in phases)} 个里程碑)")
    print()
    print("下一步:")
    print("  1. 完善里程碑的验收标准和交付物")
    print("  2. 使用 '开始里程碑' 启动第一个里程碑")
    print("  3. 开始执行会话")
    print()


if __name__ == "__main__":
    init_project_interactive()
