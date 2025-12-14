# Contributing to JagMac

Thank you for considering contributing to JagMac! 🎉

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- A clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- macOS version and JagMac version
- Any relevant log files

### Suggesting Features

We love new ideas! Open an issue with:
- A clear description of the feature
- Use cases / why it's useful
- Mockups or examples (if applicable)

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly on macOS
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Adding Cleanup Categories

To add a new cleanup category:

1. Add the category to `self.categories` in `jagmac_v2.py`
2. Add the path mapping in `scan_sizes()`
3. Add the cleanup command in `clean_selected()`
4. Test on your Mac
5. Update README.md

### Code Style

- Use clear, descriptive variable names
- Add comments for complex logic
- Follow PEP 8 for Python code
- Test on macOS before submitting

## Development Setup

1. Clone the repo
2. Make changes to `jagmac_v2.py`
3. Test with `python3 jagmac_v2.py`
4. Check logs in `logs/` for issues

## Questions?

Feel free to open an issue for any questions!

Thanks for contributing! 🚀
