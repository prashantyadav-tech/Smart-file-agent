# Smart File Agent

An AI-powered file organizer built with Python and Google's Gemini API. It analyzes file contents and suggests meaningful filenames and folder categories to help organize files.

## Features

- Analyze file contents using Google Gemini AI.
- Generate descriptive filenames.
- Organize files into relevant folders.
- Rename files, organize files, or perform both operations.
- Select files using a file picker or by entering a folder path.
- Handle API rate limits and temporary server errors with retries.
- Display successful and failed file operations.

## Project Structure

```text
Smart-file-agent/
│
├── agent/
│   ├── __init__.py
│   ├── brain.py
│   ├── harness.py
│   └── tools.py
│
├── main.py
├── requirements.txt
├── .env.example
├── .env
├── .gitignore
└── README.md
```

## Requirements

Make sure you have the following installed:

- Python 3
- pip (Python package installer)
- Google Gemini API key
- Git (optional, for cloning the repository)

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/prashantyadav-tech/Smart-file-agent.git
```

Navigate into the project directory:

```bash
cd Smart-file-agent
```

### 2. Install Dependencies

Install all required Python packages using `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

### 3. Configure the Gemini API Key

The application requires a Gemini API key to communicate with Google's Gemini AI.

**Step 1:** Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Step 2:** Create a file named `.env` in the project's root directory (the same directory as `main.py`).

**Step 3:** Add the following line to the `.env` file:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

Replace `your_actual_api_key_here` with your actual Gemini API key.

**Important:** Keep your API key private. Never upload your `.env` file to GitHub or share it publicly.

### 4. Run the Application

From the project's root directory, execute:

```bash
python main.py
```

## How to Use

1. Run the application.
2. Choose how you want to select the target folder:
   - Open the folder picker.
   - Paste or drag-and-drop the folder path.
3. Select the files you want to process, or choose `all`.
4. Choose an operation:
   - **1. Rename only** – Generate descriptive filenames.
   - **2. Organize into folders only** – Move files into relevant categories.
   - **3. Both** – Rename and organize files.
5. The application analyzes the selected files using Gemini AI.
6. Review the results displayed in the terminal.

## Error Handling

The application includes retry handling for temporary Gemini API failures.

| Error | Meaning |
|---|---|
| 429 RESOURCE_EXHAUSTED | API request or usage quota exceeded |
| 503 UNAVAILABLE | Gemini server experiencing high demand |
| Other errors | API, configuration, or application-related issue |

Temporary errors may be retried automatically. If the problem continues, check your API quota and try again later.

## Important Notes

- Keep your `.env` file private.
- Test the application using sample files or copies of your documents.
- Gemini API usage is subject to Google's quota and rate limits.
- AI-generated filenames and categories may not always be accurate.
- Review important file changes and keep backups of original files.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI Python SDK
- Tkinter
- python-dotenv

## Future Improvements

- Batch file analysis to reduce API requests.
- Support for additional file formats.
- Improved file categorization.
- Preview changes before applying them.
- More robust duplicate filename handling.

---

**Developed as a Python AI-based file organization project.**