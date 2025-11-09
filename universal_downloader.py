#!/usr/bin/env python3
"""
Universal File Downloader
Downloads files from any URL including cloud storage services (Google Drive, Dropbox, OneDrive, WPS, etc.)
"""

import requests
import os
import sys
import re
from urllib.parse import urlparse, parse_qs, unquote, urlencode
import mimetypes
from pathlib import Path


class UniversalDownloader:
    """Universal file downloader supporting multiple cloud services"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Connection': 'keep-alive',
        })
    
    def detect_service(self, url):
        """Detect the file hosting service from URL"""
        url_lower = url.lower()
        
        if 'drive.google.com' in url_lower or 'docs.google.com' in url_lower:
            return 'google_drive'
        elif 'dropbox.com' in url_lower:
            return 'dropbox'
        elif 'onedrive.live.com' in url_lower or '1drv.ms' in url_lower:
            return 'onedrive'
        elif 'docs.wps.com' in url_lower or 'docworkspace.com' in url_lower:
            return 'wps'
        elif 'box.com' in url_lower:
            return 'box'
        elif 'mediafire.com' in url_lower:
            return 'mediafire'
        elif 'mega.nz' in url_lower or 'mega.io' in url_lower:
            return 'mega'
        elif 'wetransfer.com' in url_lower:
            return 'wetransfer'
        else:
            return 'direct'
    
    def convert_google_drive_url(self, url):
        """Convert Google Drive sharing URL to direct download URL"""
        # Extract file ID from various Google Drive URL formats
        patterns = [
            r'/file/d/([a-zA-Z0-9_-]+)',
            r'id=([a-zA-Z0-9_-]+)',
            r'/open\?id=([a-zA-Z0-9_-]+)',
        ]
        
        file_id = None
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                file_id = match.group(1)
                break
        
        if file_id:
            return f'https://drive.google.com/uc?export=download&id={file_id}'
        return url
    
    def convert_dropbox_url(self, url):
        """Convert Dropbox sharing URL to direct download URL"""
        if 'dropbox.com' in url:
            # Replace 'www.dropbox.com' with 'dl.dropboxusercontent.com'
            # or change dl=0 to dl=1
            if '?dl=0' in url:
                return url.replace('?dl=0', '?dl=1')
            elif '?dl=1' not in url:
                return url + ('&' if '?' in url else '?') + 'dl=1'
        return url
    
    def convert_onedrive_url(self, url):
        """Convert OneDrive sharing URL to direct download URL"""
        if 'onedrive.live.com' in url or '1drv.ms' in url:
            # OneDrive direct download requires replacing 'redir' with 'download'
            if 'redir' in url:
                return url.replace('redir', 'download')
            # Add download parameter
            if 'download' not in url:
                return url + ('&' if '?' in url else '?') + 'download=1'
        return url
    
    def extract_filename_from_url(self, url, response=None):
        """Extract filename from URL or response headers"""
        filename = None
        
        # Try to get from Content-Disposition header
        if response and 'Content-Disposition' in response.headers:
            content_disp = response.headers['Content-Disposition']
            filename_match = re.findall(r'filename[*]?=["\']?([^"\';]+)', content_disp)
            if filename_match:
                filename = unquote(filename_match[0])
                # Remove any leading UTF-8'' prefix
                filename = re.sub(r"^UTF-8''", '', filename)
        
        # Try to get from URL query parameters (fn, filename, etc.)
        if not filename:
            parsed = urlparse(url)
            params = parse_qs(parsed.query)
            for key in ['fn', 'filename', 'file', 'name']:
                if key in params:
                    filename = unquote(params[key][0])
                    break
        
        # Try to get from URL path
        if not filename:
            parsed = urlparse(url)
            path = unquote(parsed.path)
            if path and path != '/':
                filename = os.path.basename(path)
                # Remove if it's just a hash or ID-like string
                if filename and (len(filename) > 50 or not '.' in filename):
                    filename = None
        
        # Try to guess extension from Content-Type
        if filename and '.' not in filename:
            if response and 'Content-Type' in response.headers:
                content_type = response.headers['Content-Type'].split(';')[0].strip()
                ext = mimetypes.guess_extension(content_type)
                if ext:
                    filename += ext
        
        # Default filename if nothing found
        if not filename:
            filename = 'downloaded_file'
            # Try to add extension from Content-Type
            if response and 'Content-Type' in response.headers:
                content_type = response.headers['Content-Type'].split(';')[0].strip()
                ext = mimetypes.guess_extension(content_type)
                if ext:
                    filename += ext
                else:
                    filename += '.bin'
            else:
                filename += '.bin'
        
        # Sanitize filename
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        
        return filename
    
    def download_file(self, url, output_path=None, output_filename=None, chunk_size=8192):
        """
        Download file from any URL
        
        Args:
            url (str): URL to download from
            output_path (str): Directory to save the file (default: current directory)
            output_filename (str): Custom filename (default: auto-detected)
            chunk_size (int): Download chunk size in bytes (default: 8192)
        
        Returns:
            tuple: (success: bool, message: str, filepath: str)
        """
        
        # Set default output path
        if output_path is None:
            output_path = os.getcwd()
        
        # Create output directory if it doesn't exist
        os.makedirs(output_path, exist_ok=True)
        
        try:
            print(f"🔍 Detecting service...")
            service = self.detect_service(url)
            print(f"📡 Service detected: {service}")
            
            # Convert URL based on service
            original_url = url
            if service == 'google_drive':
                url = self.convert_google_drive_url(url)
                print(f"🔄 Converted Google Drive URL")
            elif service == 'dropbox':
                url = self.convert_dropbox_url(url)
                print(f"🔄 Converted Dropbox URL")
            elif service == 'onedrive':
                url = self.convert_onedrive_url(url)
                print(f"🔄 Converted OneDrive URL")
            
            print(f"🔗 Connecting to: {url[:80]}{'...' if len(url) > 80 else ''}")
            
            # Send initial request
            response = self.session.get(url, stream=True, timeout=30, allow_redirects=True)
            
            # Handle Google Drive virus scan warning
            if service == 'google_drive' and response.status_code == 200:
                # Check if we got the virus scan warning page
                if 'text/html' in response.headers.get('Content-Type', ''):
                    content_preview = next(response.iter_content(1024), b'').decode('utf-8', errors='ignore')
                    if 'Google Drive - Virus scan warning' in content_preview:
                        print("⚠️  Google Drive virus scan detected, bypassing...")
                        # Extract confirm token
                        confirm_match = re.search(r'confirm=([0-9A-Za-z_]+)', content_preview)
                        if confirm_match:
                            confirm_token = confirm_match.group(1)
                            parsed = urlparse(url)
                            params = parse_qs(parsed.query)
                            params['confirm'] = confirm_token
                            new_url = f"{parsed.scheme}://{parsed.netloc}{parsed.path}?{urlencode(params, doseq=True)}"
                            response = self.session.get(new_url, stream=True, timeout=30)
            
            # Check if request was successful
            if response.status_code != 200:
                return False, f"❌ Error: HTTP {response.status_code} - Unable to access the file", None
            
            # Check if we got HTML instead of a file (common with some services)
            content_type = response.headers.get('Content-Type', '').lower()
            if 'text/html' in content_type and service == 'direct':
                # Try to find direct download link in HTML
                content_preview = next(response.iter_content(4096), b'').decode('utf-8', errors='ignore')
                if 'download' in content_preview.lower():
                    print("⚠️  Received HTML page, this might be a file sharing page requiring manual download")
            
            # Determine filename
            if output_filename:
                filename = output_filename
            else:
                filename = self.extract_filename_from_url(original_url, response)
            
            # Construct full filepath
            filepath = os.path.join(output_path, filename)
            
            # Handle file exists - add number suffix
            base_path = filepath
            counter = 1
            while os.path.exists(filepath):
                name, ext = os.path.splitext(base_path)
                filepath = f"{name}_{counter}{ext}"
                counter += 1
            
            # Get file size if available
            file_size = response.headers.get('Content-Length')
            if file_size:
                file_size_mb = int(file_size) / (1024 * 1024)
                print(f"📦 File size: {file_size_mb:.2f} MB")
            else:
                print(f"📦 File size: Unknown")
            
            print(f"💾 Downloading to: {filepath}")
            print(f"📝 Filename: {os.path.basename(filepath)}")
            
            # Download the file in chunks
            downloaded_size = 0
            
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=chunk_size):
                    if chunk:
                        f.write(chunk)
                        downloaded_size += len(chunk)
                        
                        # Show progress if file size is known
                        if file_size:
                            progress = (downloaded_size / int(file_size)) * 100
                            print(f"\r⏳ Progress: {progress:.1f}% ({downloaded_size / (1024*1024):.2f} MB)", end='', flush=True)
                        else:
                            print(f"\r⏳ Downloaded: {downloaded_size / (1024*1024):.2f} MB", end='', flush=True)
            
            print("\n✅ Download completed successfully!")
            print(f"📁 Saved to: {filepath}")
            
            # Show actual file size
            actual_size = os.path.getsize(filepath)
            actual_size_mb = actual_size / (1024 * 1024)
            print(f"📊 Final file size: {actual_size_mb:.2f} MB")
            
            # Warn if file is suspiciously small (might be HTML error page)
            if actual_size < 1024 and service != 'direct':
                print("⚠️  Warning: File size is very small. Please verify the downloaded file.")
            
            return True, "Download successful", filepath
            
        except requests.exceptions.Timeout:
            return False, "❌ Error: Request timed out. Please try again.", None
        except requests.exceptions.ConnectionError:
            return False, "❌ Error: Connection failed. Please check your internet connection.", None
        except requests.exceptions.RequestException as e:
            return False, f"❌ Error: {str(e)}", None
        except Exception as e:
            return False, f"❌ Unexpected error: {str(e)}", None


def download_from_url(url, output_path=None, output_filename=None):
    """
    Convenience function to download file from URL
    
    Args:
        url (str): URL to download from
        output_path (str): Directory to save the file
        output_filename (str): Custom filename
    
    Returns:
        tuple: (success: bool, message: str, filepath: str)
    """
    downloader = UniversalDownloader()
    return downloader.download_file(url, output_path, output_filename)


def main():
    """Main function for command-line usage"""
    print("=" * 70)
    print("Universal File Downloader")
    print("Supports: WPS, Google Drive, Dropbox, OneDrive, Box, and more!")
    print("=" * 70)
    
    # Get URL from command line or prompt user
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("\n🔗 Enter file URL: ").strip()
    
    if not url:
        print("❌ Error: URL is required")
        sys.exit(1)
    
    # Validate URL
    if not url.startswith(('http://', 'https://')):
        print("❌ Error: Invalid URL. Must start with http:// or https://")
        sys.exit(1)
    
    # Optional: Get output directory
    if len(sys.argv) > 2:
        output_dir = sys.argv[2]
    else:
        output_dir = input("📁 Output directory (press Enter for current directory): ").strip()
        if not output_dir:
            output_dir = None
    
    # Optional: Get custom filename
    if len(sys.argv) > 3:
        custom_filename = sys.argv[3]
    else:
        custom_filename = input("📝 Custom filename (press Enter to auto-detect): ").strip()
        if not custom_filename:
            custom_filename = None
    
    print("\n" + "-" * 70)
    
    # Download the file
    success, message, filepath = download_from_url(url, output_dir, custom_filename)
    
    print("-" * 70)
    
    if success:
        print(f"\n✨ {message}")
        return 0
    else:
        print(f"\n{message}")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
