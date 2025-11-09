# Project Structure

```
universal-file-downloader/
│
├── universal_downloader.py    # Main script with UniversalDownloader class
├── examples.py                # Example usage scenarios
├── requirements.txt           # Python dependencies
├── README.md                  # Main documentation
├── LICENSE                    # MIT License
├── CONTRIBUTING.md            # Contribution guidelines
├── PROJECT_STRUCTURE.md       # This file
├── .gitignore                 # Git ignore rules
│
└── (User creates these)
    ├── downloads/             # Default download directory
    └── tests/                 # Unit tests (future)
```

## File Descriptions

### `universal_downloader.py`
**Main Script** - The core downloader implementation

- `UniversalDownloader` class with methods:
  - `download_file()` - Main download function
  - `detect_service()` - Detects cloud service type
  - `convert_google_drive_url()` - Converts Google Drive URLs
  - `convert_dropbox_url()` - Converts Dropbox URLs
  - `convert_onedrive_url()` - Converts OneDrive URLs
  - `extract_filename_from_url()` - Extracts filename from URL/headers

- `download_from_url()` - Convenience function for quick downloads
- `main()` - Command-line interface handler

**Usage:**
- As script: `python universal_downloader.py <URL>`
- As module: `from universal_downloader import download_from_url`

### `examples.py`
**Usage Examples** - Demonstrates various use cases

Contains 7 example functions:
1. Simple direct download
2. Google Drive download
3. Dropbox download
4. WPS Documents download
5. Advanced usage with class
6. Batch download multiple files
7. Error handling patterns

### `requirements.txt`
**Dependencies** - Lists required Python packages

Currently only requires:
- `requests>=2.25.0`

### `README.md`
**Main Documentation** - Comprehensive project documentation

Sections:
- Features overview
- Installation instructions
- Usage examples for all modes
- Supported services table
- API reference
- Troubleshooting guide
- Contributing information

### `LICENSE`
**MIT License** - Open source license

Grants permission to use, modify, and distribute the software freely.

### `CONTRIBUTING.md`
**Contribution Guidelines** - How to contribute

Covers:
- Bug reporting
- Feature suggestions
- Code contribution process
- Style guidelines
- Testing requirements
- Pull request checklist

### `.gitignore`
**Git Ignore Rules** - Files to exclude from version control

Ignores:
- Python cache files (`__pycache__/`, `*.pyc`)
- Virtual environments (`venv/`, `env/`)
- IDE files (`.vscode/`, `.idea/`)
- Downloaded test files (`downloads/`)
- OS files (`.DS_Store`, `Thumbs.db`)

## Architecture Overview

### Core Components

```
┌─────────────────────────────────────────┐
│     Command Line Interface (CLI)        │
│          or Python Import               │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│      UniversalDownloader Class          │
│  ┌────────────────────────────────┐    │
│  │  1. Detect Service             │    │
│  │  2. Convert URL (if needed)    │    │
│  │  3. Download File              │    │
│  │  4. Extract Filename           │    │
│  │  5. Handle Progress            │    │
│  └────────────────────────────────┘    │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│        Requests Library (HTTP)          │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│       Cloud Services / Websites         │
│  (Google Drive, Dropbox, OneDrive, etc) │
└─────────────────────────────────────────┘
```

### Download Flow

```
1. User provides URL
   │
   ├─→ 2. Detect service type
   │      (google_drive, dropbox, wps, etc.)
   │
   ├─→ 3. Convert URL to direct download link
   │      (if cloud service)
   │
   ├─→ 4. Send HTTP GET request
   │      with appropriate headers
   │
   ├─→ 5. Handle redirects & special cases
   │      (Google virus scan, etc.)
   │
   ├─→ 6. Extract filename
   │      from URL params or headers
   │
   ├─→ 7. Download in chunks
   │      with progress tracking
   │
   └─→ 8. Save to disk
          return success/failure
```

### Service Detection Logic

```python
URL Analysis
    │
    ├─ Contains "drive.google.com" → Google Drive
    ├─ Contains "dropbox.com" → Dropbox
    ├─ Contains "onedrive.live.com" → OneDrive
    ├─ Contains "docworkspace.com" → WPS
    ├─ Contains "box.com" → Box
    ├─ Contains "mediafire.com" → MediaFire
    └─ Default → Direct Download
```

## Key Features Implementation

### 1. Service Auto-Detection
- Pattern matching on URL
- Automatic adapter selection
- Fallback to direct download

### 2. URL Conversion
- Google Drive: Extract file ID → direct download URL
- Dropbox: Change dl=0 to dl=1
- OneDrive: Add download parameter
- WPS: No conversion needed (already direct)

### 3. Filename Extraction
- Priority 1: Content-Disposition header
- Priority 2: URL query parameters (fn, filename)
- Priority 3: URL path
- Priority 4: MIME type extension
- Fallback: downloaded_file.bin

### 4. Progress Tracking
- Chunked download (8KB default)
- Real-time progress percentage
- File size display (MB)
- Download speed indication

### 5. Error Handling
- Network timeouts
- Connection errors
- HTTP error codes
- Invalid URLs
- File write errors
- Virus scan warnings

## Extension Points

### Adding New Services

To add support for a new cloud service:

1. **Update `detect_service()`**
   ```python
   elif 'newservice.com' in url_lower:
       return 'new_service'
   ```

2. **Add URL converter method**
   ```python
   def convert_new_service_url(self, url):
       # Convert sharing URL to direct download
       return converted_url
   ```

3. **Call converter in `download_file()`**
   ```python
   elif service == 'new_service':
       url = self.convert_new_service_url(url)
   ```

### Adding Tests

Future test structure:
```
tests/
├── test_service_detection.py
├── test_url_conversion.py
├── test_filename_extraction.py
├── test_download_basic.py
└── test_error_handling.py
```

## Dependencies

### Required
- **requests** (>=2.25.0): HTTP library for downloads
  - Session management
  - Streaming downloads
  - Header manipulation
  - Redirect handling

### Standard Library
- **os**: File system operations
- **sys**: Command-line argument handling
- **re**: Regular expressions for URL parsing
- **urllib.parse**: URL parsing and manipulation
- **mimetypes**: MIME type to file extension mapping
- **pathlib**: Path manipulations (optional, for future use)

## Performance Considerations

### Memory Usage
- Streaming downloads (not loading entire file into memory)
- Configurable chunk size (default 8KB)
- Suitable for large files (tested up to several GB)

### Network Optimization
- Session reuse (connection pooling)
- Appropriate timeout settings (30 seconds)
- Automatic redirect following

### Disk I/O
- Efficient chunked writing
- Automatic directory creation
- File conflict resolution (suffix numbering)

## Security Considerations

### User Privacy
- No telemetry or tracking
- Direct source-to-destination downloads
- No intermediate servers

### Safe Operations
- URL validation
- Filename sanitization (removes special characters)
- Directory traversal prevention
- File overwrite protection

## Future Enhancements

### Planned Features
- [ ] Resume interrupted downloads
- [ ] Multi-threaded batch downloads
- [ ] Download queue management
- [ ] Configuration file support
- [ ] Logging to file
- [ ] GUI interface
- [ ] Browser extension
- [ ] API rate limiting handling
- [ ] Proxy support
- [ ] Authentication for protected resources

### Testing
- [ ] Unit tests for all functions
- [ ] Integration tests with mock servers
- [ ] CI/CD pipeline (GitHub Actions)
- [ ] Code coverage reporting

### Documentation
- [ ] API documentation (Sphinx)
- [ ] Video tutorials
- [ ] FAQ section
- [ ] Troubleshooting database

## Version History

### v1.0.0 (Initial Release)
- Universal download support
- Google Drive, Dropbox, OneDrive, WPS support
- CLI and module usage
- Progress tracking
- Error handling
- Complete documentation

---

**Note:** This is a living document and will be updated as the project evolves.
