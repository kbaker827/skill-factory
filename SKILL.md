---
name: skill-factory
version: 1.0.0
description: Generate complete OpenClaw skills from templates. Creates boilerplate code, documentation, and structure automatically.
author: Kyle Baker
---

# Skill Factory

**Generate complete OpenClaw skills with one command.**

## What It Does

Creates production-ready OpenClaw skills including:
- SKILL.md documentation
- Python script with boilerplate
- tools.yaml definitions
- _meta.json metadata
- README.md
- .gitignore
- Sample code and handlers

## Usage

```bash
# Create basic skill
skill-create my-skill

# Create skill with description
skill-create my-skill --description "Does something awesome"

# Create skill from template
skill-create my-skill --template api-client

# Create with custom author
skill-create my-skill --author "Your Name"

# List available templates
skill-create --list-templates
```

## Templates

- **basic** - Minimal skill structure
- **api-client** - For API integration skills
- **gui-tool** - For GUI applications
- **automation** - For workflow automation
- **data-processor** - For data transformation
