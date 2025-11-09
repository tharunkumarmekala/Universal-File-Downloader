# Universal File Downloader 🚀

A powerful Python tool to download files from any URL, with special support for popular cloud storage services including Google Drive, Dropbox, OneDrive, WPS Documents, Box, and more.

[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## ✨ Features

- 🌐 **Universal Download Support** - Works with any direct download URL
- ☁️ **Cloud Service Integration** - Automatic URL conversion for major cloud providers:
  - Google Drive
  - Dropbox
  - OneDrive
  - WPS Documents
  - Box
  - MediaFire
  - And more!
- 📦 **Smart Filename Detection** - Automatically extracts filenames from URLs and headers
- 📊 **Progress Tracking** - Real-time download progress with file size information
- 🔄 **Automatic Redirects** - Handles URL redirects and conversions seamlessly
- ⚠️ **Error Handling** - Comprehensive error handling for network issues, timeouts, and invalid URLs
- 🎯 **Multiple Usage Modes** - Command-line interface, interactive mode, or Python module
- 🛡️ **File Safety** - Automatic file name conflict resolution
- 🔍 **Service Detection** - Automatically detects and adapts to different file hosting services

## 📋 Requirements

- Python 3.6 or higher
- `requests` library

## 🔧 Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/universal-file-downloader.git
cd universal-file-downloader
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Command-Line Interface

#### Interactive Mode
Run without arguments for guided prompts:
```bash
python universal_downloader.py
```

#### Quick Download
```bash
python universal_downloader.py "YOUR_FILE_URL"
```

#### Download to Specific Directory
```bash
python universal_downloader.py "YOUR_FILE_URL" "./downloads"
```

#### Custom Filename
```bash
python universal_downloader.py "YOUR_FILE_URL" "./downloads" "my_file.pdf"
```

### Python Module

Import and use in your Python scripts:

```python
from universal_downloader import download_from_url

# Simple download
url = "https://example.com/file.pdf"
success, message, filepath = download_from_url(url)

if success:
    print(f"Downloaded to: {filepath}")
else:
    print(f"Error: {message}")
```

#### Advanced Usage

```python
from universal_downloader import UniversalDownloader

# Create downloader instance
downloader = UniversalDownloader()

# Download with custom options
success, message, filepath = downloader.download_file(
    url="https://drive.google.com/file/d/XXXX/view",
    output_path="./my_downloads",
    output_filename="report.pdf"
)

# Check result
if success:
    print(f"Successfully downloaded to: {filepath}")
else:
    print(f"Download failed: {message}")
```

## 🌟 Examples

### Google Drive
```bash
# Shareable link
python universal_downloader.py "https://drive.google.com/file/d/1ABC123xyz/view?usp=sharing"

# Direct file ID
python universal_downloader.py "https://drive.google.com/uc?id=1ABC123xyz"
```

### Dropbox
```bash
python universal_downloader.py "https://www.dropbox.com/s/abc123/file.pdf?dl=0"
```

### OneDrive
```bash
python universal_downloader.py "https://onedrive.live.com/download?cid=ABC123"
```

### WPS Documents
```bash
python universal_downloader.py "https://in.docworkspace.com/d/sXXXXX?fn=document.pptx"
```

### Direct URLs
```bash
python universal_downloader.py "https://example.com/files/document.pdf"
```

## 🎯 Supported Services

| Service | Status | Auto-Conversion |
|---------|--------|----------------|
| Google Drive | ✅ Full Support | ✅ Yes |
| Dropbox | ✅ Full Support | ✅ Yes |
| OneDrive | ✅ Full Support | ✅ Yes |
| WPS Documents | ✅ Full Support | ✅ Yes |
| Box | ✅ Full Support | ⚠️ Partial |
| MediaFire | ✅ Full Support | ⚠️ Partial |
| Direct URLs | ✅ Full Support | N/A |
| WeTransfer | ⚠️ Limited | ⚠️ Partial |
| MEGA | ⚠️ Limited | ❌ No |

## 📖 API Reference

### `download_from_url(url, output_path=None, output_filename=None)`

Convenience function to download a file.

**Parameters:**
- `url` (str): The URL to download from
- `output_path` (str, optional): Directory to save the file. Defaults to current directory
- `output_filename` (str, optional): Custom filename. Auto-detected if not provided

**Returns:**
- `tuple`: `(success: bool, message: str, filepath: str)`

### `UniversalDownloader` Class

#### Methods

##### `download_file(url, output_path=None, output_filename=None, chunk_size=8192)`

Download a file from any URL.

**Parameters:**
- `url` (str): URL to download from
- `output_path` (str, optional): Directory path
- `output_filename` (str, optional): Custom filename
- `chunk_size` (int, optional): Download chunk size in bytes (default: 8192)

**Returns:**
- `tuple`: `(success: bool, message: str, filepath: str)`

##### `detect_service(url)`

Detect the file hosting service from URL.

**Returns:**
- `str`: Service name ('google_drive', 'dropbox', 'onedrive', 'wps', 'direct', etc.)

## 🔒 Privacy & Security

- No data is collected or sent to third parties
- Downloads are performed directly from source to your local machine
- All operations are performed locally on your computer
- User-Agent headers are used only to ensure compatibility with hosting services

## ⚠️ Limitations

- Some services (like MEGA) require additional authentication and are not fully supported
- Files behind login walls or requiring authentication may not be downloadable
- Very large files (>5GB) may timeout depending on your connection
- Some services may have rate limiting or download quotas

## 🐛 Troubleshooting

### "HTTP 403 Forbidden" Error
- The file may be private or require authentication
- Try accessing the URL in your browser first
- Check if the sharing permissions are set correctly

### "HTTP 404 Not Found" Error
- The URL may be expired or invalid
- Verify the link is still accessible
- Check if the file has been deleted

### Very Small File Downloaded
- You may have downloaded an HTML error page
- Verify the URL is a direct download link
- Check if the service requires special handling

### Google Drive Virus Scan Warning
- The script automatically handles this for most files
- Very large files may require manual download confirmation

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 💡 Use Cases

- **Backup Cloud Files** - Download files from cloud storage for backup
- **Automation** - Integrate into scripts for automated file downloads
- **Batch Downloads** - Download multiple files programmatically
- **Web Scraping** - Extract and download files from websites
- **Data Collection** - Gather datasets from various sources
- **File Migration** - Transfer files between different cloud services

## 🙏 Acknowledgments

- Thanks to all contributors who have helped improve this tool
- Inspired by the need for a simple, universal file downloader

## 📧 Contact

For questions, suggestions, or issues, please open an issue on GitHub.

---

**⭐ If you find this tool useful, please consider giving it a star!**
