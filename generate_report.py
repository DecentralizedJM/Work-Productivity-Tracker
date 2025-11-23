#!/usr/bin/env python3
"""
Main script to generate work wins reports from Logseq journal entries
"""

import argparse
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from logseq_reader import LogseqReader
from gemini_processor import GeminiProcessor
from report_generator import ReportGenerator


def main():
    parser = argparse.ArgumentParser(
        description="Generate work wins report from Logseq journal entries"
    )
    parser.add_argument(
        "--period",
        choices=["week", "month", "quarter"],
        default="month",
        help="Time period for the report (default: month)"
    )
    parser.add_argument(
        "--days",
        type=int,
        help="Custom number of days to include (overrides --period)"
    )
    parser.add_argument(
        "--validate",
        action="store_true",
        help="Validate Logseq setup without generating report"
    )
    
    args = parser.parse_args()
    
    # Determine number of days
    period_days = {
        "week": 7,
        "month": 30,
        "quarter": 90
    }
    days = args.days if args.days else period_days[args.period]
    
    try:
        print("🔍 Initializing Work Wins Tracker...\n")
        
        # Initialize components
        reader = LogseqReader()
        
        # Validate setup
        if not reader.validate_setup():
            print("\n❌ Setup validation failed. Please check your configuration.")
            return 1
        
        if args.validate:
            print("\n✅ Setup validated successfully!")
            return 0
        
        print(f"\n📖 Reading journal entries from last {days} days...")
        content = reader.get_all_content(days)
        
        if not content.strip():
            print("⚠️  No journal entries found for this period.")
            return 1
        
        print(f"   Found {len(content)} characters of content")
        
        print(f"\n🤖 Processing notes with Gemini AI...")
        processor = GeminiProcessor()
        structured_data = processor.extract_structured_data(content, args.period)
        
        print(f"\n📝 Generating {args.period}ly report...")
        generator = ReportGenerator()
        output_file = generator.generate_report(structured_data, args.period)
        
        print(f"\n✅ Report generated successfully!")
        print(f"📄 Output: {output_file}\n")
        
        # Print summary
        if structured_data.get('summary'):
            print("Summary:")
            print(f"  {structured_data['summary']}\n")
        
        if structured_data.get('metrics'):
            metrics = structured_data['metrics']
            print("Quick Stats:")
            print(f"  - Tasks: {metrics.get('total_tasks', 0)}")
            print(f"  - High Impact Wins: {metrics.get('high_impact_wins', 0)}")
            print(f"  - Projects: {metrics.get('active_projects', 0)}\n")
        
        return 0
        
    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure to:")
        print("1. Install Logseq and create your first journal entry")
        print("2. Update config.yaml with your Logseq graph path")
        return 1
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure to:")
        print("1. Create a .env file with your GEMINI_API_KEY")
        print("2. Get your API key from https://aistudio.google.com/app/apikey")
        return 1
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
