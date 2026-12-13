"""Build the submission from tracked repository files, excluding generated ZIPs."""
from pathlib import Path
import subprocess
import zipfile

root = Path(__file__).resolve().parents[1]
output = root / 'output' / 'Task6_submission.zip'
output.parent.mkdir(exist_ok=True)
files = subprocess.check_output(['git', 'ls-files', '-z'], cwd=root).decode().split('\0')
with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as archive:
    for name in filter(None, files):
        path = root / name
        if path.is_file():
            archive.write(path, 'Task6/' + name)
with zipfile.ZipFile(output) as archive:
    if archive.testzip() is not None:
        raise RuntimeError('ZIP integrity check failed')
print(output)
