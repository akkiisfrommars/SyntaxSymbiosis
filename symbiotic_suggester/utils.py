import sys

def print_error(message):
    """Prints an error message to stderr."""
    print(f"Error: {message}", file=sys.stderr)

def get_language_from_extension(filename):
    """Infers programming language from file extension."""
    extensions = {
        "py": "python",
        "rs": "rust",
        "js": "javascript",
        "java": "java",
        "cpp": "c++",
        "c": "c",
        "go": "go",
        "rb": "ruby",
        "php": "php",
        "swift": "swift",
        "kt": "kotlin",
        "ts": "typescript",
    }
    ext = filename.split('.')[-1]
    return extensions.get(ext.lower(), "unknown")
