# Quick Start Guide

Get started with Universal File Downloader in 60 seconds! ⚡

## 🚀 Super Quick Start

```bash
# 1. Install dependency
pip install requests

# 2. Download a file
python universal_downloader.py "YOUR_FILE_URL"
```

That's it! Your file is downloaded to the current directory.

## 📋 Step-by-Step Guide

### Step 1: Installation

**Option A: Clone from GitHub**
```bash
git clone https://github.com/yourusername/universal-file-downloader.git
cd universal-file-downloader
pip install -r requirements.txt
```

**Option B: Download Files**
1. Download `universal_downloader.py`
2. Run: `pip install requests`

### Step 2: Basic Usage

**Interactive Mode (Easiest)**
```bash
python universal_downloader.py
```
Then follow the prompts to enter:
- File URL
- Download directory (optional)
- Custom filename (optional)

**Direct Command (Fastest)**
```bash
python universal_downloader.py "https://example.com/file.pdf"
```

**With Custom Location**
```bash
python universal_downloader.py "https://example.com/file.pdf" "./my_downloads"
```

**With Custom Filename**
```bash
python universal_downloader.py "https://example.com/file.pdf" "./my_downloads" "report.pdf"
```

### Step 3: Cloud Services

**Google Drive**
```bash
# Just paste the sharing link
python universal_downloader.py "https://drive.google.com/file/d/1ABC123xyz/view?usp=sharing"
```

**Dropbox**
```bash
python universal_downloader.py "https://www.dropbox.com/s/abc123/file.pdf?dl=0"
```

**OneDrive**
```bash
python universal_downloader.py "https://onedrive.live.com/download?cid=ABC123"
```

**WPS Documents**
```bash
python universal_downloader.py "https://in.docworkspace.com/d/sXXXXX?fn=document.pptx"
```

## 🐍 Using as Python Module

**Simple Download**
```python
from universal_downloader import download_from_url

url = "https://example.com/file.pdf"
success, message, filepath = download_from_url(url)

if success:
    print(f"Downloaded to: {filepath}")
else:
    print(f"Error: {message}")
```

**Custom Options**
```python
from universal_downloader import download_from_url

success, message, filepath = download_from_url(
    url="https://example.com/file.pdf",
    output_path="./downloads",
    output_filename="my_file.pdf"
)
```

**Advanced Usage**
```python
from universal_downloader import UniversalDownloader

# Create instance
downloader = UniversalDownloader()

# Check service type
service = downloader.detect_service(url)
print(f"Service: {service}")

# Download
success, message, filepath = downloader.download_file(url)
```

## 🎯 Common Use Cases

### Download Multiple Files
```python
from universal_downloader import download_from_url

urls = [
    "https://example.com/file1.pdf",
    "https://example.com/file2.pdf",
    "https://example.com/file3.pdf"
]

for url in urls:
    download_from_url(url, output_path="./batch_downloads")
```

### Download with Error Handling
```python
from universal_downloader import download_from_url

url = "https://example.com/file.pdf"
success, message, filepath = download_from_url(url)

if success:
    # Process the file
    print(f"File ready at: {filepath}")
else:
    # Handle error
    print(f"Download failed: {message}")
    # Maybe retry, log error, or notify user
```

### Check Service Before Download
```python
from universal_downloader import UniversalDownloader

downloader = UniversalDownloader()
url = "https://drive.google.com/file/d/ABC/view"

# Detect service
service = downloader.detect_service(url)

if service == "google_drive":
    print("Downloading from Google Drive...")
    # Special handling if needed

success, message, filepath = downloader.download_file(url)
```

## ⚠️ Common Issues & Solutions

### Issue: "Module not found: requests"
**Solution:**
```bash
pip install requests
```

### Issue: "HTTP 403 Forbidden"
**Solution:**
- File might be private
- Check sharing permissions
- Try accessing URL in browser first

### Issue: "HTTP 404 Not Found"
**Solution:**
- URL might be expired
- Verify the link is still valid
- File may have been deleted

### Issue: Downloaded file is very small (< 1KB)
**Solution:**
- Might have downloaded error page HTML
- Verify URL is direct download link
- Check if authentication is required

### Issue: Google Drive "Virus scan warning"
**Solution:**
- Script automatically handles this
- Large files might need manual confirmation
- Wait and retry if needed

## 📱 Real-World Examples

### Backup Important Documents
```bash
# Create backup directory
mkdir backups

# Download documents
python universal_downloader.py "https://drive.google.com/file/d/ABC/view" "./backups"
python universal_downloader.py "https://dropbox.com/s/xyz/doc.pdf" "./backups"
```

### Download Course Materials
```python
from universal_downloader import download_from_url

course_files = {
    "Lecture 1": "https://university.edu/lecture1.pdf",
    "Lecture 2": "https://university.edu/lecture2.pdf",
    "Assignment": "https://university.edu/assignment.pdf"
}

for name, url in course_files.items():
    print(f"Downloading {name}...")
    download_from_url(url, output_path="./course_materials")
```

### Automated Backup Script
```python
#!/usr/bin/env python3
from universal_downloader import download_from_url
import datetime

# Configuration
URLS = [
    "https://company.com/daily_report.pdf",
    "https://company.com/backup.zip"
]

# Create dated folder
date_str = datetime.datetime.now().strftime("%Y-%m-%d")
backup_dir = f"./backups/{date_str}"

# Download all files
for url in URLS:
    success, message, filepath = download_from_url(url, output_path=backup_dir)
    if success:
        print(f"✅ {filepath}")
    else:
        print(f"❌ Failed: {message}")
```

## 🎓 Next Steps

1. **Read Full Documentation**: Check [README.md](README.md) for complete features
2. **See More Examples**: Look at [examples.py](examples.py) for advanced usage
3. **Contribute**: Read [CONTRIBUTING.md](CONTRIBUTING.md) to help improve the project
4. **Report Issues**: Found a bug? Open an issue on GitHub

## 💡 Tips

- Use **absolute URLs** (starting with http:// or https://)
- **Test the URL** in your browser first to ensure it's accessible
- **Large files** may take time - be patient!
- **Check disk space** before downloading large files
- **Use custom filenames** to organize downloads better

## 🆘 Need Help?

- Check [README.md](README.md) for detailed documentation
- Look at [examples.py](examples.py) for code examples
- Open an issue on GitHub with your question
- Make sure to include:
  - The URL you're trying to download (if public)
  - Error message (if any)
  - Your Python version
  - Operating system

---

**Happy Downloading! 🎉**

*For more details, see the [full README](README.md)*
