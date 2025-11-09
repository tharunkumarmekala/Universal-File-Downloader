#!/usr/bin/env python3
"""
Example usage scenarios for Universal File Downloader
"""

from universal_downloader import download_from_url, UniversalDownloader


def example_1_simple_download():
    """Example 1: Simple direct download"""
    print("\n" + "=" * 70)
    print("Example 1: Simple Download from Direct URL")
    print("=" * 70)
    
    url = "https://example.com/file.pdf"
    success, message, filepath = download_from_url(url)
    
    if success:
        print(f"✅ Success! File saved to: {filepath}")
    else:
        print(f"❌ Failed: {message}")


def example_2_google_drive():
    """Example 2: Download from Google Drive"""
    print("\n" + "=" * 70)
    print("Example 2: Download from Google Drive")
    print("=" * 70)
    
    # Google Drive shareable link
    url = "https://drive.google.com/file/d/1ABC123xyz/view?usp=sharing"
    
    success, message, filepath = download_from_url(
        url=url,
        output_path="./downloads/google_drive"
    )
    
    if success:
        print(f"✅ Success! File saved to: {filepath}")
    else:
        print(f"❌ Failed: {message}")


def example_3_dropbox():
    """Example 3: Download from Dropbox"""
    print("\n" + "=" * 70)
    print("Example 3: Download from Dropbox")
    print("=" * 70)
    
    url = "https://www.dropbox.com/s/abc123xyz/document.pdf?dl=0"
    
    success, message, filepath = download_from_url(
        url=url,
        output_path="./downloads/dropbox",
        output_filename="my_document.pdf"
    )
    
    if success:
        print(f"✅ Success! File saved to: {filepath}")
    else:
        print(f"❌ Failed: {message}")


def example_4_wps_documents():
    """Example 4: Download from WPS Documents"""
    print("\n" + "=" * 70)
    print("Example 4: Download from WPS Documents")
    print("=" * 70)
    
    url = "https://in.docworkspace.com/d/sIITukYl51da-yAY?sa=601.1123&ps=1&fn=SECOND%20DC%20MEETING.pptx"
    
    success, message, filepath = download_from_url(url)
    
    if success:
        print(f"✅ Success! File saved to: {filepath}")
    else:
        print(f"❌ Failed: {message}")


def example_5_advanced_usage():
    """Example 5: Advanced usage with class instance"""
    print("\n" + "=" * 70)
    print("Example 5: Advanced Usage with UniversalDownloader Class")
    print("=" * 70)
    
    # Create downloader instance
    downloader = UniversalDownloader()
    
    # Detect service
    url = "https://drive.google.com/file/d/1ABC123xyz/view"
    service = downloader.detect_service(url)
    print(f"🔍 Detected service: {service}")
    
    # Download with custom settings
    success, message, filepath = downloader.download_file(
        url=url,
        output_path="./downloads",
        output_filename="custom_name.pdf",
        chunk_size=16384  # Larger chunk size for faster downloads
    )
    
    if success:
        print(f"✅ Success! File saved to: {filepath}")
    else:
        print(f"❌ Failed: {message}")


def example_6_batch_download():
    """Example 6: Batch download multiple files"""
    print("\n" + "=" * 70)
    print("Example 6: Batch Download Multiple Files")
    print("=" * 70)
    
    urls = [
        "https://example.com/file1.pdf",
        "https://drive.google.com/file/d/1ABC/view",
        "https://www.dropbox.com/s/xyz/file2.pdf",
    ]
    
    results = []
    for i, url in enumerate(urls, 1):
        print(f"\n📥 Downloading file {i}/{len(urls)}...")
        success, message, filepath = download_from_url(
            url=url,
            output_path="./downloads/batch"
        )
        results.append((url, success, filepath))
    
    # Summary
    print("\n" + "-" * 70)
    print("📊 Download Summary:")
    print("-" * 70)
    successful = sum(1 for _, success, _ in results if success)
    print(f"✅ Successful: {successful}/{len(urls)}")
    print(f"❌ Failed: {len(urls) - successful}/{len(urls)}")


def example_7_error_handling():
    """Example 7: Proper error handling"""
    print("\n" + "=" * 70)
    print("Example 7: Error Handling")
    print("=" * 70)
    
    url = "https://invalid-url-example.com/nonexistent.pdf"
    
    try:
        success, message, filepath = download_from_url(url)
        
        if success:
            print(f"✅ File downloaded: {filepath}")
            # Do something with the file
            with open(filepath, 'rb') as f:
                file_content = f.read()
                print(f"📄 File size: {len(file_content)} bytes")
        else:
            print(f"⚠️  Download failed: {message}")
            # Handle failure (retry, log error, notify user, etc.)
            
    except Exception as e:
        print(f"❌ Unexpected error: {e}")


def main():
    """Run all examples"""
    print("🚀 Universal File Downloader - Examples")
    print("=" * 70)
    print("\nNote: These examples use placeholder URLs.")
    print("Replace them with real URLs to test actual downloads.\n")
    
    # Uncomment the examples you want to run:
    
    # example_1_simple_download()
    # example_2_google_drive()
    # example_3_dropbox()
    # example_4_wps_documents()
    # example_5_advanced_usage()
    # example_6_batch_download()
    # example_7_error_handling()
    
    print("\n✨ Done! Check the examples.py file to see the code.")


if __name__ == "__main__":
    main()
