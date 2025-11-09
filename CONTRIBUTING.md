# Contributing to Universal File Downloader

Thank you for your interest in contributing to Universal File Downloader! This document provides guidelines and instructions for contributing.

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Python version and operating system
- Example URL (if applicable)

### Suggesting Features

We welcome feature suggestions! Please create an issue with:
- Clear description of the feature
- Use case and benefits
- Any implementation ideas

### Code Contributions

1. **Fork the Repository**
   ```bash
   git clone https://github.com/yourusername/universal-file-downloader.git
   cd universal-file-downloader
   ```

2. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make Your Changes**
   - Write clean, readable code
   - Follow PEP 8 style guidelines
   - Add comments for complex logic
   - Update documentation if needed

4. **Test Your Changes**
   ```bash
   python universal_downloader.py "test_url"
   ```

5. **Commit Your Changes**
   ```bash
   git add .
   git commit -m "Add: Brief description of changes"
   ```

6. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Go to the original repository
   - Click "New Pull Request"
   - Select your branch
   - Provide a clear description of changes

## 📝 Code Style Guidelines

### Python Style
- Follow PEP 8
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and concise

### Example:
```python
def download_file(url, output_path=None):
    """
    Download file from URL to specified path.
    
    Args:
        url (str): The URL to download from
        output_path (str, optional): Directory to save file
    
    Returns:
        tuple: (success, message, filepath)
    """
    # Implementation here
    pass
```

### Comments
- Use comments to explain **why**, not **what**
- Keep comments up-to-date with code changes
- Use inline comments sparingly

## 🧪 Testing

Before submitting a pull request:

1. Test with multiple URL types:
   - Direct URLs
   - Google Drive
   - Dropbox
   - OneDrive
   - WPS Documents

2. Test edge cases:
   - Invalid URLs
   - Network errors
   - Large files
   - Special characters in filenames

3. Test on different platforms (if possible):
   - Windows
   - macOS
   - Linux

## 📚 Documentation

When adding features:
- Update README.md with usage examples
- Add docstrings to new functions
- Update examples.py if applicable
- Document any new dependencies

## 🐛 Debugging

When fixing bugs:
- Reference the issue number in commit message
- Add test case to prevent regression
- Document the fix in code comments

## 🎯 Priority Areas

We especially welcome contributions in:
- Support for additional cloud services
- Performance improvements
- Better error handling
- Cross-platform compatibility
- Unit tests
- Documentation improvements

## 📋 Pull Request Checklist

Before submitting:
- [ ] Code follows PEP 8 style guidelines
- [ ] All functions have docstrings
- [ ] Changes are tested and working
- [ ] README is updated (if needed)
- [ ] No unnecessary dependencies added
- [ ] Commit messages are clear
- [ ] Branch is up-to-date with main

## 🎨 Commit Message Format

Use clear, descriptive commit messages:

```
Add: New feature description
Fix: Bug description
Update: Change description
Docs: Documentation changes
Refactor: Code refactoring
Test: Test-related changes
```

Examples:
- `Add: Support for Box.com downloads`
- `Fix: Google Drive virus scan bypass`
- `Update: Improve filename detection logic`
- `Docs: Add installation instructions`

## 🚫 What Not to Do

- Don't submit PRs with unrelated changes
- Don't add unnecessary dependencies
- Don't remove existing functionality without discussion
- Don't include personal/sensitive information
- Don't submit code that breaks existing features

## 💬 Getting Help

If you need help:
- Check existing issues and discussions
- Create a new issue with your question
- Tag it with "question" label

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🙏 Thank You!

Your contributions help make this project better for everyone. We appreciate your time and effort!

---

**Questions?** Feel free to open an issue or start a discussion.
