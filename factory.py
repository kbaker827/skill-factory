#!/usr/bin/env python3
"""
Skill Factory - Generate OpenClaw skills from templates
"""

import os
import sys
import json
from pathlib import Path
from datetime import datetime


TEMPLATES = {
    'basic': {
        'description': 'A basic OpenClaw skill',
        'has_gui': False,
        'has_api': False,
    },
    'api-client': {
        'description': 'API integration skill',
        'has_gui': False,
        'has_api': True,
    },
    'gui-tool': {
        'description': 'GUI application skill',
        'has_gui': True,
        'has_api': False,
    },
    'automation': {
        'description': 'Workflow automation skill',
        'has_gui': False,
        'has_api': False,
    },
    'data-processor': {
        'description': 'Data transformation skill',
        'has_gui': False,
        'has_api': False,
    },
}


class SkillFactory:
    """Generate skills from templates"""
    
    def __init__(self, output_dir=None):
        self.output_dir = output_dir or os.path.expanduser('~/.openclaw/workspace/skills')
    
    def create_skill(self, name, template='basic', description=None, author='OpenClaw User'):
        """Create a new skill"""
        print(f"🏭 Creating skill: {name}")
        print(f"   Template: {template}")
        
        # Validate template
        if template not in TEMPLATES:
            print(f"❌ Unknown template: {template}")
            print(f"   Available: {', '.join(TEMPLATES.keys())}")
            return False
        
        # Create skill directory
        skill_dir = os.path.join(self.output_dir, name)
        if os.path.exists(skill_dir):
            print(f"❌ Skill directory already exists: {skill_dir}")
            return False
        
        os.makedirs(skill_dir)
        
        template_info = TEMPLATES[template]
        desc = description or template_info['description']
        
        # Generate files
        self._create_skill_md(skill_dir, name, desc, author)
        self._create_python_script(skill_dir, name, template_info)
        self._create_tools_yaml(skill_dir, name, template_info)
        self._create_meta_json(skill_dir, name, desc, author)
        self._create_readme(skill_dir, name, desc)
        self._create_gitignore(skill_dir)
        
        print(f"✅ Skill created: {skill_dir}")
        print(f"\nNext steps:")
        print(f"  1. cd {skill_dir}")
        print(f"  2. Edit the generated files")
        print(f"  3. Test your skill")
        print(f"  4. Publish with: skill-publish")
        
        return True
    
    def _create_skill_md(self, skill_dir, name, description, author):
        """Create SKILL.md"""
        content = f"""---
name: {name}
version: 1.0.0
description: {description}
author: {author}
---

# {name.replace('-', ' ').title()}

{description}

## Installation

```bash
openclaw skills install {name}
```

## Usage

```
Example usage here
```

## Features

- Feature 1
- Feature 2
- Feature 3

## Configuration

Add to your OpenClaw config:

```json
{{
  "skills": {{
    "{name}": {{
      "setting": "value"
    }}
  }}
}}
```

## Tools

- `execute_{name.replace('-', '_')}` - Main tool

## Author

{author}

## License

MIT
"""
        
        with open(os.path.join(skill_dir, 'SKILL.md'), 'w') as f:
            f.write(content)
        
        print("  ✓ SKILL.md created")
    
    def _create_python_script(self, skill_dir, name, template_info):
        """Create Python script"""
        module_name = name.replace('-', '_')
        
        if template_info.get('has_gui'):
            content = self._gui_template(module_name)
        elif template_info.get('has_api'):
            content = self._api_template(module_name)
        else:
            content = self._basic_template(module_name)
        
        with open(os.path.join(skill_dir, f'{module_name}.py'), 'w') as f:
            f.write(content)
        
        print("  ✓ Python script created")
    
    def _basic_template(self, module_name):
        return f"""#!/usr/bin/env python3
\"\"\"
{module_name} skill
\"\"\"

import os


def execute_{module_name}():
    \"\"\"
    Execute {module_name} operation
    \"\"\"
    # TODO: Implement your skill logic here
    return "Hello from {module_name}!"


if __name__ == '__main__':
    result = execute_{module_name}()
    print(result)
"""
    
    def _api_template(self, module_name):
        return f"""#!/usr/bin/env python3
\"\"\"
{module_name} skill - API Client
\"\"\"

import os
import requests
from typing import Optional, Dict, Any


API_BASE_URL = "https://api.example.com"


def execute_{module_name}(endpoint: str = "/", method: str = "GET") -> str:
    \"\"\"
    Execute {module_name} API call
    \"\"\"
    try:
        url = f"{{API_BASE_URL}}{{endpoint}}"
        
        if method.upper() == "GET":
            response = requests.get(url, timeout=30)
        elif method.upper() == "POST":
            response = requests.post(url, timeout=30)
        else:
            return f"Unsupported method: {{method}}"
        
        response.raise_for_status()
        return f"Success: {{response.text[:200]}}"
        
    except Exception as e:
        return f"Error: {{str(e)}}"


if __name__ == '__main__':
    result = execute_{module_name}()
    print(result)
"""
    
    def _gui_template(self, module_name):
        return f"""#!/usr/bin/env python3
\"\"\"
{module_name} skill - GUI Application
\"\"\"

import tkinter as tk
from tkinter import ttk


class {module_name.title().replace('_', '')}App:
    def __init__(self, root):
        self.root = root
        self.root.title("{module_name.replace('_', ' ').title()}")
        self.root.geometry("600x400")
        
        self.setup_ui()
    
    def setup_ui(self):
        \"\"\"Setup the user interface\"\"\"
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Welcome to {module_name.replace('_', ' ').title()}", 
                 font=('Helvetica', 16, 'bold')).pack(pady=20)
        
        ttk.Button(frame, text="Run", command=self.run_action).pack(pady=10)
    
    def run_action(self):
        \"\"\"Main action\"\"\"
        print("Action triggered!")


def main():
    root = tk.Tk()
    app = {module_name.title().replace('_', '')}App(root)
    root.mainloop()


if __name__ == '__main__':
    main()
"""
    
    def _create_tools_yaml(self, skill_dir, name, template_info):
        """Create tools.yaml"""
        module_name = name.replace('-', '_')
        
        content = f"""tools:
  execute_{module_name}:
    description: Execute {name} operation
    parameters: {{}}
    examples:
      - "Run {name}"
      - "Execute {name}"
    handler: {module_name}.execute_{module_name}
"""
        
        with open(os.path.join(skill_dir, 'tools.yaml'), 'w') as f:
            f.write(content)
        
        print("  ✓ tools.yaml created")
    
    def _create_meta_json(self, skill_dir, name, description, author):
        """Create _meta.json"""
        meta = {{
            "name": name,
            "version": "1.0.0",
            "description": description,
            "author": author,
            "tags": ["openclaw", "skill"],
            "min_openclaw_version": "2025.1.0"
        }}
        
        with open(os.path.join(skill_dir, '_meta.json'), 'w') as f:
            json.dump(meta, f, indent=2)
        
        print("  ✓ _meta.json created")
    
    def _create_readme(self, skill_dir, name, description):
        """Create README.md"""
        content = f"""# {name}

{description}

## Installation

```bash
openclaw skills install {name}
```

## Usage

See SKILL.md for detailed usage instructions.

## Features

- Easy to install
- Ready to use
- Well documented

## License

MIT License
"""
        
        with open(os.path.join(skill_dir, 'README.md'), 'w') as f:
            f.write(content)
        
        print("  ✓ README.md created")
    
    def _create_gitignore(self, skill_dir):
        """Create .gitignore"""
        content = """__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
*.egg-info/
.venv
venv/
.DS_Store
"""
        
        with open(os.path.join(skill_dir, '.gitignore'), 'w') as f:
            f.write(content)
        
        print("  ✓ .gitignore created")
    
    def list_templates(self):
        """List available templates"""
        print("🏭 Available Templates:\n")
        
        for name, info in TEMPLATES.items():
            print(f"  {name}")
            print(f"    {info['description']}")
            features = []
            if info.get('has_gui'):
                features.append('GUI')
            if info.get('has_api'):
                features.append('API Client')
            if features:
                print(f"    Features: {', '.join(features)}")
            print()


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Create OpenClaw skills from templates')
    parser.add_argument('name', nargs='?', help='Skill name')
    parser.add_argument('--template', default='basic', help='Template to use')
    parser.add_argument('--description', help='Skill description')
    parser.add_argument('--author', default='OpenClaw User', help='Author name')
    parser.add_argument('--list-templates', action='store_true', help='List available templates')
    parser.add_argument('--output', help='Output directory')
    
    args = parser.parse_args()
    
    factory = SkillFactory(output_dir=args.output)
    
    if args.list_templates:
        factory.list_templates()
    elif args.name:
        factory.create_skill(
            name=args.name,
            template=args.template,
            description=args.description,
            author=args.author
        )
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
