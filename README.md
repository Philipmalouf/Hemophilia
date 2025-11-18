# Palestine Hemophilia Community Website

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
