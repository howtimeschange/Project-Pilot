#!/usr/bin/env python3
"""
Project Pilot - 项目状态管理脚本
管理 .project-pilot/ 目录下的所有项目状态文件
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional


class ProjectPilot:
    """项目状态管理器"""
    
    def __init__(self, project_root: str = "."):
        self.project_root = Path(project_root)
        self.pilot_dir = self.project_root / ".project-pilot"
        
    def init_project(self, name: str, version: str, target_date: str, phases: list) -> dict:
        """初始化新项目"""
        self.pilot_dir.mkdir(exist_ok=True)
        (self.pilot_dir / "milestones").mkdir(exist_ok=True)
        (self.pilot_dir / "sessions").mkdir(exist_ok=True)
        (self.pilot_dir / "checkpoints").mkdir(exist_ok=True)
        (self.pilot_dir / "quality-reports").mkdir(exist_ok=True)
        
        project = {
            "name": name,
            "version": version,
            "start_date": datetime.now().strftime("%Y-%m-%d"),
            "target_date": target_date,
            "status": "active",
            "phases": phases,
            "current_milestone": None,
            "quality_gates": ["code_review", "test_coverage", "docs_complete"],
            "total_sessions": 0,
            "completed_sessions": 0
        }
        
        self._write_json(self.pilot_dir / "project.json", project)
        return project
    
    def load_project(self) -> Optional[dict]:
        """加载项目配置"""
        project_file = self.pilot_dir / "project.json"
        if not project_file.exists():
            return None
        return self._read_json(project_file)
    
    def create_milestone(self, milestone_id: str, name: str, phase: str,
                        definition_of_done: list, acceptance_criteria: list,
                        deliverables: list, estimated_hours: int,
                        dependencies: list = None, risks: list = None) -> dict:
        """创建新里程碑"""
        milestone = {
            "id": milestone_id,
            "name": name,
            "phase": phase,
            "status": "pending",
            "start_date": None,
            "completion_date": None,
            "definition_of_done": definition_of_done,
            "acceptance_criteria": acceptance_criteria,
            "deliverables": deliverables,
            "estimated_hours": estimated_hours,
            "actual_hours": 0,
            "risks": risks or [],
            "dependencies": dependencies or [],
            "tasks_completed": 0,
            "tasks_total": len(definition_of_done),
            "quality_gates_passed": []
        }
        
        self._write_json(self.pilot_dir / "milestones" / f"{milestone_id}.json", milestone)
        return milestone
    
    def start_milestone(self, milestone_id: str) -> dict:
        """开始里程碑"""
        milestone = self._read_json(self.pilot_dir / "milestones" / f"{milestone_id}.json")
        milestone["status"] = "in_progress"
        milestone["start_date"] = datetime.now().strftime("%Y-%m-%d")
        self._write_json(self.pilot_dir / "milestones" / f"{milestone_id}.json", milestone)
        
        # 更新项目当前里程碑
        project = self.load_project()
        project["current_milestone"] = milestone_id
        self._write_json(self.pilot_dir / "project.json", project)
        
        return milestone
    
    def complete_milestone(self, milestone_id: str) -> dict:
        """完成里程碑"""
        milestone = self._read_json(self.pilot_dir / "milestones" / f"{milestone_id}.json")
        milestone["status"] = "completed"
        milestone["completion_date"] = datetime.now().strftime("%Y-%m-%d")
        self._write_json(self.pilot_dir / "milestones" / f"{milestone_id}.json", milestone)
        return milestone
    
    def create_session(self, milestone_id: str, objective: str, 
                      planned_tasks: list) -> dict:
        """创建新执行会话"""
        project = self.load_project()
        session_num = project["total_sessions"] + 1
        session_id = f"session-{datetime.now().strftime('%Y%m%d')}-{session_num:03d}"
        
        session = {
            "session_id": session_id,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "milestone": milestone_id,
            "objective": objective,
            "planned_tasks": planned_tasks,
            "completed_tasks": [],
            "blockers": [],
            "output_files": [],
            "start_time": datetime.now().isoformat(),
            "end_time": None,
            "quality_check": {
                "code_review": False,
                "test_pass": False,
                "docs_update": False
            },
            "next_session_plan": ""
        }
        
        self._write_json(self.pilot_dir / "sessions" / f"{session_id}.json", session)
        
        # 更新项目统计
        project["total_sessions"] = session_num
        self._write_json(self.pilot_dir / "project.json", project)
        
        return session
    
    def complete_session(self, session_id: str, completed_tasks: list,
                        output_files: list, next_plan: str) -> dict:
        """完成会话"""
        session = self._read_json(self.pilot_dir / "sessions" / f"{session_id}.json")
        session["completed_tasks"] = completed_tasks
        session["output_files"] = output_files
        session["next_session_plan"] = next_plan
        session["end_time"] = datetime.now().isoformat()
        self._write_json(self.pilot_dir / "sessions" / f"{session_id}.json", session)
        
        # 更新里程碑进度
        milestone = self._read_json(self.pilot_dir / "milestones" / f"{session['milestone']}.json")
        milestone["tasks_completed"] += len(completed_tasks)
        self._write_json(self.pilot_dir / "milestones" / f"{session['milestone']}.json", milestone)
        
        # 更新项目统计
        project = self.load_project()
        project["completed_sessions"] += 1
        self._write_json(self.pilot_dir / "project.json", project)
        
        return session
    
    def create_checkpoint(self, checkpoint_type: str, milestone_id: str,
                         checks: dict, status: str, notes: str = "") -> dict:
        """创建检查点"""
        checkpoint_id = f"checkpoint-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
        checkpoint = {
            "checkpoint_id": checkpoint_id,
            "type": checkpoint_type,  # start, progress, deviation, completion
            "milestone": milestone_id,
            "date": datetime.now().isoformat(),
            "checks": checks,
            "status": status,  # pass, fail, warning
            "notes": notes
        }
        
        self._write_json(self.pilot_dir / "checkpoints" / f"{checkpoint_id}.json", checkpoint)
        return checkpoint
    
    def get_dashboard(self) -> dict:
        """获取项目仪表板数据"""
        project = self.load_project()
        if not project:
            return None
        
        # 计算整体进度
        milestones = []
        completed = 0
        total_progress = 0
        
        for phase in project["phases"]:
            for ms_id in phase.get("milestones", []):
                ms_file = self.pilot_dir / "milestones" / f"{ms_id}.json"
                if ms_file.exists():
                    ms = self._read_json(ms_file)
                    milestones.append(ms)
                    if ms["status"] == "completed":
                        completed += 1
                    total_progress += self._calc_milestone_progress(ms)
        
        total_milestones = len(milestones)
        overall_progress = (total_progress / total_milestones * 100) if total_milestones > 0 else 0
        
        # 当前里程碑
        current_ms = None
        if project["current_milestone"]:
            ms_file = self.pilot_dir / "milestones" / f"{project['current_milestone']}.json"
            if ms_file.exists():
                current_ms = self._read_json(ms_file)
        
        # 最近的会话
        recent_sessions = []
        sessions_dir = self.pilot_dir / "sessions"
        if sessions_dir.exists():
            session_files = sorted(sessions_dir.glob("*.json"), reverse=True)[:5]
            for f in session_files:
                recent_sessions.append(self._read_json(f))
        
        return {
            "project": project,
            "overall_progress": round(overall_progress, 1),
            "completed_milestones": completed,
            "total_milestones": total_milestones,
            "current_milestone": current_ms,
            "recent_sessions": recent_sessions
        }
    
    def _calc_milestone_progress(self, milestone: dict) -> float:
        """计算里程碑进度"""
        if milestone["status"] == "completed":
            return 100.0
        if milestone["status"] == "pending":
            return 0.0
        # in_progress
        total = milestone.get("tasks_total", 1)
        completed = milestone.get("tasks_completed", 0)
        return (completed / total * 100) if total > 0 else 0
    
    def _read_json(self, path: Path) -> dict:
        """读取 JSON 文件"""
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    
    def _write_json(self, path: Path, data: dict):
        """写入 JSON 文件"""
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)


def main():
    """命令行入口"""
    if len(sys.argv) < 2:
        print("Usage: python project_manager.py <command> [args...]")
        print("Commands: init, dashboard, start-milestone, complete-milestone, create-session, complete-session")
        sys.exit(1)
    
    command = sys.argv[1]
    pilot = ProjectPilot()
    
    if command == "init":
        if len(sys.argv) < 5:
            print("Usage: init <name> <version> <target_date>")
            sys.exit(1)
        phases = json.loads(sys.argv[5]) if len(sys.argv) > 5 else []
        result = pilot.init_project(sys.argv[2], sys.argv[3], sys.argv[4], phases)
        print(json.dumps(result, indent=2))
    
    elif command == "dashboard":
        result = pilot.get_dashboard()
        print(json.dumps(result, indent=2))
    
    elif command == "start-milestone":
        if len(sys.argv) < 3:
            print("Usage: start-milestone <milestone_id>")
            sys.exit(1)
        result = pilot.start_milestone(sys.argv[2])
        print(json.dumps(result, indent=2))
    
    elif command == "complete-milestone":
        if len(sys.argv) < 3:
            print("Usage: complete-milestone <milestone_id>")
            sys.exit(1)
        result = pilot.complete_milestone(sys.argv[2])
        print(json.dumps(result, indent=2))
    
    elif command == "create-session":
        if len(sys.argv) < 5:
            print("Usage: create-session <milestone_id> <objective> <planned_tasks_json>")
            sys.exit(1)
        tasks = json.loads(sys.argv[4])
        result = pilot.create_session(sys.argv[2], sys.argv[3], tasks)
        print(json.dumps(result, indent=2))
    
    elif command == "complete-session":
        if len(sys.argv) < 6:
            print("Usage: complete-session <session_id> <completed_tasks_json> <output_files_json> <next_plan>")
            sys.exit(1)
        completed = json.loads(sys.argv[3])
        outputs = json.loads(sys.argv[4])
        result = pilot.complete_session(sys.argv[2], completed, outputs, sys.argv[5])
        print(json.dumps(result, indent=2))
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
