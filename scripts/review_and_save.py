#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from code_review_agent import CodeReviewAgent
import subprocess

def get_staged_files():
    out = subprocess.check_output(['git','diff','--cached','--name-only'])
    return out.decode().splitlines()

def get_staged_file_content(path):
    try:
        content = subprocess.check_output(['git','show', f':{path}'])
        try:
            return content.decode('utf-8', errors='ignore')  # safely ignore decode errors
        except UnicodeDecodeError:
            return ''
    except subprocess.CalledProcessError:
        try:
            with open(path,'r',encoding='utf-8', errors='ignore') as fh:
                return fh.read()
        except:
            return ''

def main():
    staged = get_staged_files()
    if not staged:
        print("No staged files; skipping review.")
        return 0
    combined = ""
    for f in staged:
        combined += f"\n# File: {f}\n"
        combined += get_staged_file_content(f)
    agent = CodeReviewAgent()
    agent.review_code(combined)
    out = agent.write_review_to_markdown('code_review.md')
    print(out)
    subprocess.check_call(['git','add','code_review.md'])
    return 0

if __name__ == '__main__':
    sys.exit(main())
