### Halo: Tap-and-Forgot File Organizer

Halo is a lightweight, fully automated file organizer for Windows. It dynamically sorts your files based on their extensions, keeping your Downloads, Documents, Pictures, Music, and Videos folders clean and organized — all without manual intervention.

## Features

- **Extension-based organization**: Automatically creates folders for each file type (e.g., MP4, PDF, PNG) and moves files accordingly.

- **Duplicate handling**: Files with the same name are automatically renamed (1), (2), etc., preventing overwrites.

- **Top-level file monitoring**: Only organizes files in the root of monitored folders; subfolders are left untouched.

- **Real-time monitoring**: Halo automatically organizes new files as soon as they appear.

- **Safe operation**: Skips system, hidden, AppData, OneDrive, and other sensitive files.

## How To Use

1. Download the latest release from the GitHub [Releases](https://github.com/kUrOSH1R0oo/Halo/releases/download/FileOrganizer/halo.exe) page.

2. Extract or place Halo.exe anywhere on your computer.

3. Run **halo.exe** — it will start monitoring your folders automatically:
    - Downloads
    - Documents
    - Pictures
    - Music
    - Videos

4. Halo will automatically organize existing top-level files and monitor new files in real-time.

## Run Halo on Windows Startup

To have Halo start automatically when Windows boots:

1. Press Win + R, type:

```powershell
shell:startup
```

and press Enter. This opens the current user’s Startup folder.

2. Copy **halo.exe** into this folder.

3. Now, every time you log in, Halo will start automatically and continue organizing your files in the background.

*Note: No admin privileges are required for this method.*

## Logging

Halo logs its actions in Halo.log in your user folder, including:

- File movements
- Duplicate renaming (1), (2), etc.
- Any errors or skipped files

## License

Halo is under [MIT License](https://github.com/kUrOSH1R0oo/Halo/blob/main/LICENSE)
