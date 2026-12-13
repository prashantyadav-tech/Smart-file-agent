import os
import tkinter as tk
from tkinter import filedialog
from agent.brain import analyze_file
from agent.tools import read_file_snippet, apply_file_change

def get_target_folder() -> str | None:
    print("How would you like to select the folder?")
    print("  1. Open Folder Picker window")
    print("  2. Paste / Drag-and-drop folder path")
    mode = input("Enter 1 or 2: ").strip()

    if mode == "1":
        print("Opening folder picker...")
        root = tk.Tk()
        root.withdraw()
        root.attributes("-topmost", True)
        folder = filedialog.askdirectory(title="Select a folder to organize")
        root.destroy()
        return folder

    elif mode == "2":
        raw_path = input("Paste or drag folder here (press Enter for current folder): ").strip()
        return raw_path.strip('"').strip("'") or os.getcwd()

    else:
        print("Invalid option.")
        return None

def run_agent():
    # Step 1: Select target folder via GUI picker or pasted path
    base_folder = get_target_folder()

    if not base_folder or not os.path.isdir(base_folder):
        print("No valid folder selected. Exiting.")
        return

    print(f"\nWorking inside: {base_folder}")

    # Step 2: List all valid files in the folder
    all_files = [
        f for f in os.listdir(base_folder)
        if os.path.isfile(os.path.join(base_folder, f)) and not f.startswith(".")
    ]

    if not all_files:
        print("No files found in this folder.")
        return

    print("\nFiles available:")
    for idx, fname in enumerate(all_files, start=1):
        print(f"  {idx}. {fname}")

    # Step 3: Let the user pick specific files
    raw_selection = input("\nSelect file numbers (e.g., 1,3 or 'all'): ").strip().lower()

    if raw_selection == "all":
        selected_files = all_files
    else:
        indices = [int(x.strip()) - 1 for x in raw_selection.split(",") if x.strip().isdigit()]
        selected_files = [all_files[i] for i in indices if 0 <= i < len(all_files)]

    if not selected_files:
        print("No valid files selected. Exiting.")
        return

    # Step 4: Ask ONCE what action to perform on the selected files
    print(f"\nSelected {len(selected_files)} file(s): {', '.join(selected_files)}")
    print("What should the agent do with these selected files?")
    print("  1. Rename only")
    print("  2. Organize into folders only")
    print("  3. Both (Rename + Organize)")
    choice = input("Enter 1, 2, or 3: ").strip()

    if choice not in {"1", "2", "3"}:
        print("Invalid choice. Exiting.")
        return

    # Step 5: Execute Model + Tools loop on selected files
    print("\nProcessing...")
    completed = 0
    failed = 0
    for filename in selected_files:
        filepath = os.path.join(base_folder, filename)
        try:
            content = read_file_snippet(filepath)
            _, ext = os.path.splitext(filename)
            decision = analyze_file(filename, content)

            if choice == "1":
                target_folder = base_folder
                final_name = f"{decision['new_name'].strip()}{ext}"
            elif choice == "2":
                target_folder = os.path.join(base_folder, decision["category"].strip())
                final_name = filename
            else:
                target_folder = os.path.join(base_folder, decision["category"].strip())
                final_name = f"{decision['new_name'].strip()}{ext}"

            new_path = apply_file_change(filepath, target_folder, final_name)
            completed += 1
            print(f"[DONE] {filename}  --->  {os.path.relpath(new_path, base_folder)}")
        except Exception as exc:
            failed += 1
            print(f"[FAILED] {filename}: {exc}")

    print(f"\nFinished. Successful: {completed} | Failed: {failed}")
