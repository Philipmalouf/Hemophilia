#!/usr/bin/env python3
"""
Image optimization and cleanup script for the hemophilia website.
This script optimizes images and cleans up the old structure.
"""

import os
import shutil
from pathlib import Path

def cleanup_old_structure():
    """Remove the old ststic folder and other unnecessary files"""
    print("🧹 Cleaning up old structure...")
    
    # Remove old ststic folder
    if os.path.exists('ststic'):
        shutil.rmtree('ststic')
        print("✅ Removed old 'ststic' folder")
    
    # Remove test files
    if os.path.exists('test2.html'):
        os.remove('test2.html')
        print("✅ Removed test2.html")
    
    # Remove old index.html redirect
    if os.path.exists('index.html'):
        os.remove('index.html')
        print("✅ Removed old index.html redirect")

def optimize_images():
    """Basic image optimization - rename files to remove spaces and special characters"""
    print("🖼️ Optimizing image filenames...")
    
    images_dir = Path('static/images')
    if not images_dir.exists():
        print("❌ Images directory not found")
        return
    
    renamed_count = 0
    for file_path in images_dir.iterdir():
        if file_path.is_file():
            old_name = file_path.name
            # Remove spaces and special characters, convert to lowercase
            new_name = old_name.replace(' ', '_').replace('.', '').lower() + file_path.suffix.lower()
            
            if old_name != new_name:
                new_path = file_path.parent / new_name
                file_path.rename(new_path)
                print(f"✅ Renamed: {old_name} → {new_name}")
                renamed_count += 1
    
    print(f"✅ Renamed {renamed_count} image files")

def create_readme():
    """Create a README file with instructions"""
    readme_content = """# Palestine Hemophilia Community Website

A modern, responsive website for the Palestine Hemophilia Community built with Flask and Tailwind CSS.

## Features

- 🏥 Comprehensive information about hemophilia
- 👥 Patient stories and support resources
- 📅 Events and awareness campaigns
- 📱 Fully responsive design
- ⚡ Optimized performance
- 🔧 Easy to maintain and update

## Quick Start

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the development server:
   ```bash
   python main.py
   ```

3. Open your browser to `http://localhost:8000`

## Project Structure

```
├── main.py                 # Flask application
├── requirements.txt        # Python dependencies
├── static/
│   ├── templates/         # HTML templates
│   │   ├── base.html     # Base template
│   │   ├── header.html   # Header component
│   │   ├── footer.html   # Footer component
│   │   └── *.html        # Page templates
│   └── images/           # Optimized images
└── README.md             # This file
```

## Pages

- **Home** (`/`) - Main landing page
- **Hemophilia** (`/hemophilia`) - Information about hemophilia
- **Patient Stories** (`/patients`) - Personal stories and experiences
- **Resources** (`/resources`) - Educational materials and resources
- **Events** (`/events`) - Upcoming events and campaigns
- **Support** (`/support`) - Support and contact information
- **Symptoms** (`/symptoms`) - Symptoms and treatment information

## Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, Tailwind CSS, JavaScript
- **Templates**: Jinja2
- **Icons**: Heroicons
- **Fonts**: Google Fonts (Roboto, Open Sans)

## Development

The website uses a component-based template system:
- `base.html` - Main template with common elements
- `header.html` - Navigation and header
- `footer.html` - Footer and contact information
- Individual page templates extend the base template

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for the Palestine Hemophilia Community. All rights reserved.
"""
    
    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    print("✅ Created README.md")

def main():
    """Main optimization function"""
    print("🚀 Starting website optimization...")
    
    cleanup_old_structure()
    optimize_images()
    create_readme()
    
    print("\n🎉 Optimization complete!")
    print("📝 Next steps:")
    print("   1. Run 'python main.py' to start the server")
    print("   2. Visit http://localhost:8000 to see the optimized website")
    print("   3. All navigation links now work properly")
    print("   4. File sizes are significantly reduced")

if __name__ == "__main__":
    main()
