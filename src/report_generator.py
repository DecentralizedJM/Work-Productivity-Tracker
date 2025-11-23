"""Generate formatted reports from structured data"""

import os
from datetime import datetime
from pathlib import Path
from typing import Dict
import yaml
import json


class ReportGenerator:
    """Generates formatted reports from extracted work data"""
    
    def __init__(self, config_path: str = "config.yaml"):
        """Initialize report generator with configuration"""
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        
        self.output_folder = Path(self.config['report']['output_folder'])
        self.output_folder.mkdir(exist_ok=True)
        
        self.report_format = self.config['report']['format']
    
    def generate_report(self, data: Dict, period: str = "monthly") -> str:
        """
        Generate a formatted report from structured data
        
        Args:
            data: Structured data dictionary from Gemini processor
            period: Time period (e.g., "monthly", "weekly")
            
        Returns:
            Path to the generated report file
        """
        timestamp = datetime.now().strftime("%Y-%m-%d")
        
        if self.report_format == "markdown":
            report_content = self._generate_markdown(data, period)
            filename = f"{period}_report_{timestamp}.md"
        elif self.report_format == "json":
            report_content = json.dumps(data, indent=2)
            filename = f"{period}_report_{timestamp}.json"
        else:
            report_content = self._generate_markdown(data, period)
            filename = f"{period}_report_{timestamp}.md"
        
        output_path = self.output_folder / filename
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        return str(output_path)
    
    def _generate_markdown(self, data: Dict, period: str) -> str:
        """Generate a markdown formatted report"""
        report = []
        
        # Header
        report.append(f"# {period.capitalize()} Work Report")
        report.append(f"\n**Generated:** {datetime.now().strftime('%B %d, %Y')}")
        report.append(f"\n---\n")
        
        # Summary
        report.append("## 📊 Summary\n")
        report.append(data.get('summary', 'No summary available.'))
        report.append("\n")
        
        # Metrics
        if 'metrics' in data:
            metrics = data['metrics']
            report.append("### Key Metrics\n")
            report.append(f"- **Total Tasks Completed:** {metrics.get('total_tasks', 0)}")
            report.append(f"- **High Impact Wins:** {metrics.get('high_impact_wins', 0)}")
            report.append(f"- **Active Projects:** {metrics.get('active_projects', 0)}")
            report.append("\n")
        
        # Wins
        if data.get('wins'):
            report.append("## 🏆 Wins & Achievements\n")
            for win in data['wins']:
                report.append(f"- **{win.get('achievement', 'Achievement')}**")
                if 'significance' in win:
                    report.append(f"  - {win['significance']}")
            report.append("\n")
        
        # Tasks Completed
        if data.get('tasks_completed'):
            report.append("## ✅ Tasks Completed\n")
            # Group by impact
            high_impact = [t for t in data['tasks_completed'] if t.get('impact') == 'high']
            medium_impact = [t for t in data['tasks_completed'] if t.get('impact') == 'medium']
            low_impact = [t for t in data['tasks_completed'] if t.get('impact') == 'low']
            
            if high_impact:
                report.append("### High Impact")
                for task in high_impact:
                    report.append(f"- {task.get('description', '')}")
                report.append("")
            
            if medium_impact:
                report.append("### Medium Impact")
                for task in medium_impact:
                    report.append(f"- {task.get('description', '')}")
                report.append("")
            
            if low_impact:
                report.append("### Standard Tasks")
                for task in low_impact:
                    report.append(f"- {task.get('description', '')}")
                report.append("")
        
        # Projects
        if data.get('projects'):
            report.append("## 🚀 Projects\n")
            for project in data['projects']:
                status_emoji = {"completed": "✅", "in-progress": "🔄", "started": "🆕"}.get(
                    project.get('status', ''), "📋"
                )
                report.append(f"### {status_emoji} {project.get('name', 'Project')}")
                report.append(f"**Status:** {project.get('status', 'unknown').title()}")
                if 'key_updates' in project:
                    report.append(f"\n{project['key_updates']}\n")
            report.append("")
        
        # Meetings
        if data.get('meetings'):
            report.append("## 🤝 Meetings & Collaborations\n")
            for meeting in data['meetings']:
                report.append(f"- **{meeting.get('topic', 'Meeting')}**")
                if 'key_outcomes' in meeting:
                    report.append(f"  - {meeting['key_outcomes']}")
            report.append("\n")
        
        # Learnings
        if data.get('learnings'):
            report.append("## 📚 Learnings & Insights\n")
            for learning in data['learnings']:
                report.append(f"- **{learning.get('insight', 'Learning')}**")
                if 'application' in learning:
                    report.append(f"  - Application: {learning['application']}")
            report.append("\n")
        
        # Challenges
        if data.get('challenges'):
            report.append("## ⚠️ Challenges & Resolutions\n")
            for challenge in data['challenges']:
                report.append(f"- **Issue:** {challenge.get('issue', 'Challenge')}")
                if 'resolution' in challenge:
                    report.append(f"  - **Resolution:** {challenge['resolution']}")
            report.append("\n")
        
        # Goals
        if data.get('goals'):
            report.append("## 🎯 Goals & Objectives\n")
            for goal in data['goals']:
                report.append(f"- **{goal.get('objective', 'Goal')}**")
                if 'progress' in goal:
                    report.append(f"  - Progress: {goal['progress']}")
            report.append("\n")
        
        # Footer
        report.append("---\n")
        report.append(f"*Report generated automatically from Logseq journal entries*")
        
        return "\n".join(report)


if __name__ == "__main__":
    # Test the generator
    test_data = {
        "period": "monthly",
        "summary": "Productive month with 3 major wins and 2 projects completed.",
        "tasks_completed": [
            {"description": "Shipped authentication feature", "impact": "high"},
            {"description": "Fixed payment bug", "impact": "medium"}
        ],
        "wins": [
            {"achievement": "Launched new product", "significance": "Increased revenue by 20%"}
        ],
        "projects": [
            {"name": "Website Redesign", "status": "completed", "key_updates": "Launched successfully"}
        ],
        "metrics": {"total_tasks": 15, "high_impact_wins": 3, "active_projects": 2}
    }
    
    generator = ReportGenerator()
    output_file = generator.generate_report(test_data, "test")
    print(f"Report generated: {output_file}")
