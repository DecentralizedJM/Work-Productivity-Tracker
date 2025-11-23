"""Read and parse Logseq journal entries"""

import os
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict
import yaml


class LogseqReader:
    """Reads markdown journal entries from Logseq"""
    
    def __init__(self, config_path: str = "config.yaml"):
        """Initialize the Logseq reader with configuration"""
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        
        self.graph_path = Path(self.config['logseq']['graph_path'])
        self.journal_folder = self.config['logseq']['journal_folder']
        self.journal_path = self.graph_path / self.journal_folder
        
        if not self.journal_path.exists():
            raise FileNotFoundError(
                f"Logseq journal folder not found: {self.journal_path}\n"
                f"Please check your config.yaml settings."
            )
    
    def get_entries_for_period(self, days: int = 30) -> List[Dict[str, str]]:
        """
        Get all journal entries for the specified number of days
        
        Args:
            days: Number of days to retrieve (default: 30 for monthly)
            
        Returns:
            List of dictionaries with date and content
        """
        entries = []
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        current_date = start_date
        while current_date <= end_date:
            entry = self._read_entry_for_date(current_date)
            if entry:
                entries.append(entry)
            current_date += timedelta(days=1)
        
        return entries
    
    def _read_entry_for_date(self, date: datetime) -> Dict[str, str]:
        """
        Read a single journal entry for a specific date
        
        Logseq typically names journal files as: YYYY_MM_DD.md
        """
        # Try different date formats that Logseq might use
        formats = [
            date.strftime("%Y_%m_%d.md"),
            date.strftime("%Y-%m-%d.md"),
            date.strftime("%b_%dth_%Y.md").replace("_1th_", "_1st_").replace("_2th_", "_2nd_").replace("_3th_", "_3rd_"),
        ]
        
        for filename in formats:
            file_path = self.journal_path / filename
            if file_path.exists():
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    return {
                        'date': date.strftime("%Y-%m-%d"),
                        'content': content,
                        'filename': filename
                    }
        
        return None
    
    def get_all_content(self, days: int = 30) -> str:
        """
        Get all journal content as a single string for the specified period
        
        Args:
            days: Number of days to retrieve
            
        Returns:
            Combined content from all entries
        """
        entries = self.get_entries_for_period(days)
        combined = []
        
        for entry in entries:
            combined.append(f"\n## {entry['date']}\n")
            combined.append(entry['content'])
        
        return "\n".join(combined)
    
    def validate_setup(self) -> bool:
        """Validate that Logseq is properly configured"""
        if not self.graph_path.exists():
            print(f"❌ Logseq graph not found: {self.graph_path}")
            return False
        
        if not self.journal_path.exists():
            print(f"❌ Journal folder not found: {self.journal_path}")
            return False
        
        # Check if there are any journal files
        journal_files = list(self.journal_path.glob("*.md"))
        if not journal_files:
            print(f"⚠️  No journal entries found in: {self.journal_path}")
            return False
        
        print(f"✅ Logseq setup validated")
        print(f"   Graph: {self.graph_path}")
        print(f"   Journal entries found: {len(journal_files)}")
        return True


if __name__ == "__main__":
    # Test the reader
    reader = LogseqReader()
    if reader.validate_setup():
        entries = reader.get_entries_for_period(7)
        print(f"\nFound {len(entries)} entries in last 7 days")
