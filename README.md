# Smart File Organizer & Renamer Agent

A lightweight AI agent built in Python that reads file contents, generates clean descriptive filenames, and sorts selected files into category folders automatically.

## Architecture (Model + Tools + Harness)
* **`agent/brain.py` (Model):** Connects to `gemini-2.5-flash` and enforces structured JSON output (`category` and `new_name`).
* **`agent/tools.py` (Tools):** Deterministic Python OS functions (`read_file_snippet` and `apply_file_change`) with overwrite protection.
* **`agent/harness.py` (Harness):** Handles folder selection (GUI picker or terminal path), batch file selection, user action choice, and safe execution.

## Setup & Usage

**Clone the repository:**
   ```bash
   git clone [https://github.com/prashantyadav-tech/Smart-file-agent.git](https://github.com/prashantyadav-tech/Smart-file-agent.git)
   cd Smart-file-agent