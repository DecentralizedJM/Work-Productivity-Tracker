# Work Wins Tracker 🏆

Automatically generate structured monthly reports from your unstructured Logseq journal entries using Gemini AI.

## 📋 What It Does

- **Read** your daily notes from Logseq (plain markdown journal entries)
- **Process** unstructured text using Gemini AI
- **Extract** tasks, wins, projects, meetings, learnings, and more
- **Generate** beautiful markdown reports with metrics and insights

## 🚀 Quick Start

### 1. Install Logseq

Download and install Logseq from [logseq.com](https://logseq.com/)

**First-time Logseq setup:**
1. Open Logseq
2. Create a new graph (or open existing)
3. Click on today's journal page
4. Start writing your daily notes (no special format needed!)

Example notes:
```
- Shipped the authentication feature today
- Had a great meeting with the design team about Q1 roadmap
- Fixed that annoying bug in the payment flow
- Started learning about Docker
```

**Find your Logseq graph path:**
- **macOS**: Usually `~/Documents/Logseq` or `~/Library/Mobile Documents/iCloud~com~logseq~logseq/Documents/`
- **Linux**: Usually `~/Documents/Logseq`
- **Windows**: Usually `C:\Users\YourName\Documents\Logseq`

To confirm: In Logseq, go to Settings → Advanced → Graph path

### 2. Set Up This Project

```bash
cd work-wins-tracker

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
```

### 3. Get Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the key

### 4. Configure

**Edit `.env` file:**
```env
GEMINI_API_KEY=your_actual_api_key_here
```

**Edit `config.yaml`:**
```yaml
logseq:
  graph_path: "/Users/yourname/Documents/Logseq/YourGraph"  # Update this!
  journal_folder: "journals"
```

### 5. Validate Setup

```bash
python generate_report.py --validate
```

You should see:
```
✅ Logseq setup validated
   Graph: /Users/yourname/Documents/Logseq/YourGraph
   Journal entries found: 45
```

### 6. Generate Your First Report

```bash
# Monthly report (last 30 days)
python generate_report.py --period month

# Weekly report (last 7 days)
python generate_report.py --period week

# Custom period (e.g., last 14 days)
python generate_report.py --days 14
```

Reports are saved to the `reports/` folder.

## 📊 What Gets Extracted

From your unstructured notes, Gemini extracts:

- ✅ **Tasks Completed** (with impact level)
- 🏆 **Wins & Achievements**
- 🚀 **Project Updates**
- 🤝 **Meetings & Outcomes**
- 📚 **Learnings & Insights**
- ⚠️ **Challenges & Resolutions**
- 🎯 **Goals & Progress**
- 📈 **Metrics** (totals, high-impact items)

## 📁 Project Structure

```
work-wins-tracker/
├── src/
│   ├── logseq_reader.py      # Reads Logseq markdown files
│   ├── gemini_processor.py   # AI processing with Gemini
│   └── report_generator.py   # Creates formatted reports
├── reports/                   # Generated reports (created automatically)
├── generate_report.py         # Main script
├── config.yaml               # Configuration
├── .env                      # API keys (create from .env.example)
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## ⚙️ Configuration

### `config.yaml` Options

```yaml
logseq:
  graph_path: "/path/to/your/logseq"  # REQUIRED: Update this
  journal_folder: "journals"           # Default Logseq folder name

gemini:
  model: "gemini-2.0-flash-exp"       # Fast and efficient
  temperature: 0.7                     # Creativity level (0-1)

report:
  output_folder: "reports"
  format: "markdown"                   # Options: markdown, json
  
  categories:                          # What to extract
    - tasks_completed
    - wins
    - projects
    - meetings
    - learnings
    - challenges
    - goals
```

## 💡 Usage Examples

### Standard Monthly Report
```bash
python generate_report.py
```

### Weekly Check-in
```bash
python generate_report.py --period week
```

### Custom Period (e.g., last quarter)
```bash
python generate_report.py --days 90
```

### Validate Configuration
```bash
python generate_report.py --validate
```

## 📝 Sample Report Output

```markdown
# Monthly Work Report

**Generated:** November 24, 2025

---

## 📊 Summary

Productive month with significant progress on 3 major projects.
Completed 47 tasks including high-impact feature launches and bug fixes.
Strong collaboration with design and product teams.

### Key Metrics

- **Total Tasks Completed:** 47
- **High Impact Wins:** 8
- **Active Projects:** 3

## 🏆 Wins & Achievements

- **Launched New Authentication System**
  - Improved security and reduced login time by 40%
- **Shipped Payment Integration**
  - Enables international transactions, expanding market reach

... (continues with more sections)
```

## 🔧 Troubleshooting

### "Logseq journal folder not found"
- Check your `config.yaml` → `graph_path`
- Verify the path in Logseq Settings → Advanced → Graph path
- Make sure you've created at least one journal entry in Logseq

### "GEMINI_API_KEY not found"
- Make sure you created `.env` file (copy from `.env.example`)
- Add your API key: `GEMINI_API_KEY=your_key_here`
- Don't commit `.env` to git (it's in `.gitignore`)

### "No journal entries found"
- Write some entries in Logseq first!
- Click "Journals" in Logseq sidebar to access daily pages
- Type anything - the AI will structure it later

### Report looks empty
- Make sure you have journal entries for the time period
- Try a shorter period: `--days 7`
- Check if your notes contain work-related content

## 🔐 Privacy & Security

- ✅ **All processing happens locally** - journal files never leave your machine
- ✅ **Only text is sent to Gemini** - for AI processing
- ✅ **API keys stored locally** - in `.env` (never committed to git)
- ✅ **Reports saved locally** - in `reports/` folder

## 🎯 Tips for Best Results

1. **Write naturally** - Don't format your notes specially, just write
2. **Be specific** - "Shipped auth feature" is better than "worked on stuff"
3. **Write daily** - Even 2-3 bullet points per day adds up
4. **Include context** - Mention impact, outcomes, or learnings when relevant
5. **Review reports monthly** - Use them for performance reviews, retrospectives

## 🚧 Future Enhancements

Potential additions:
- [ ] HTML report format
- [ ] Slack/Email integration
- [ ] Trend analysis across months
- [ ] Custom report templates
- [ ] Multi-language support

## 📄 License

MIT

## 🤝 Contributing

Feel free to submit issues or pull requests!

---

**Questions?** Open an issue or check the [Logseq Documentation](https://docs.logseq.com/)
