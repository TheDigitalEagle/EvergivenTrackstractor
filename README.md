# EvergivenTextractor

Batch-extract tracking numbers from shipping-label photos using [RapidOCR](https://github.com/RapidAI/RapidOCR) via Python. The tool is designed for Windows, macOS, and Linux, and its default layout plays nicely with container bind mounts.

## Folder Layout

```
EvergivenTextractor/
├─ extract_tracking_numbers.py
├─ requirements.txt
├─ run.sh / run.ps1 / run.cmd
├─ source/           # place input label images here
└─ out/              # CSV results written here
```

Create the `source` directory (if it doesn’t already exist) and drop your `.jpg/.jpeg/.png` label photos inside. The extractor writes `out/tracking_numbers.csv` by default; both directories can be replaced via command-line flags or container mounts.

## Requirements

- Python 3.9 or newer.
- Ability to install Python wheels (Windows users may need the "Microsoft Visual C++ Redistributable").

## Quick Start

1. **Set up the project**
   ```bash
   mkdir -p source out
   ```
   Copy your images into `source/`.
2. **Create a virtual environment**
   - Windows PowerShell
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - macOS/Linux
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the extractor** (defaults to `./source` -> `./out/tracking_numbers.csv`)
   ```bash
   python extract_tracking_numbers.py
   ```

Use the helper scripts (`run.sh`, `run.ps1`, or `run.cmd`) after the virtualenv is created to shortcut the command above.

## Customising the Run

```bash
python extract_tracking_numbers.py \
    --image-dir /path/to/images \
    --output /path/to/results/tracking_numbers.csv \
    --min-digits 13 \
    --extensions .jpg .jpeg .png
```

- `--image-dir`: Directory containing label images.
- `--output`: Destination for the CSV result (parent folders are created automatically).
- `--min-digits`: Ignore OCR hits shorter than this many characters.
- `--extensions`: Limit processing to specific file extensions.

## Containerisation (Optional)

Mount the host image directory into `/app/source` (or another target) and an output directory into `/app/out`, then run the script inside the container. No code changes are required beyond adjusting `--image-dir` / `--output` if you prefer different mount points. The defaults line up with the folder structure shown above.

## Notes

- The script picks the highest-confidence alphanumeric candidate per label. Manually review any blanks or suspicious results logged to stderr.
- RapidOCR automatically handles skew, rotation, and moderate blur, but extremely poor-quality photos may still need manual intervention.
