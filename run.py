#!/usr/bin/env python3
"""OPS System - Main Entry Point"""
import sys
import argparse

def main():
    parser = argparse.ArgumentParser(description='OPS System')
    parser.add_argument('--cli', action='store_true', help='Run CLI interface')
    parser.add_argument('--host', default='0.0.0.0', help='Host for web server')
    parser.add_argument('--port', type=int, default=5000, help='Port for web server')
    args = parser.parse_args()
    
    if args.cli:
        from cli.interface import main_menu
        main_menu()
    else:
        from app import create_app
        app = create_app()
        print(f"\n{'='*50}")
        print("  OPS System - Operations Support Platform")
        print(f"{'='*50}")
        print(f"  Web UI: http://localhost:{args.port}")
        print(f"  CLI:   python run.py --cli")
        print(f"{'='*50}\n")
        app.run(host=args.host, port=args.port, debug=True)

if __name__ == '__main__':
    main()
