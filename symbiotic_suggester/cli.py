import argparse
import sys
from symbiotic_suggester.core import SymbioticSuggester
from symbiotic_suggester.utils import print_error, get_language_from_extension

def main():
    parser = argparse.ArgumentParser(description="Symbiotic Syntax Suggester: AI-powered code alternative suggestions.")
    parser.add_argument("file", help="Path to the code file to analyze.")
    parser.add_argument("-l", "--language", help="Programming language (e.g., python, rust). Defaults to inferring from file extension.", default=None)
    parser.add_argument("-s", "--style", help="Stylistic preference (e.g., idiomatic, pythonic, concise).", default="idiomatic")
    
    args = parser.parse_args()
    
    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            code_snippet = f.read()
    except FileNotFoundError:
        print_error(f"File not found: {args.file}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Error reading file {args.file}: {e}")
        sys.exit(1)

    language = args.language
    if not language:
        language = get_language_from_extension(args.file)
        if language == "unknown":
            print_error(f"Could not infer language from {args.file}. Please specify with --language.")
            sys.exit(1)

    try:
        suggester = SymbioticSuggester()
        suggestion = suggester.suggest_alternatives(code_snippet, language, args.style)
        
        print(f"--- Original Code ({language}) ---")
        print(code_snippet)
        print("\n--- Suggested Alternative ---")
        print(suggestion)
        
    except ValueError as ve:
        print_error(str(ve))
        sys.exit(1)
    except Exception as e:
        print_error(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
