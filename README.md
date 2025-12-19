# 🔄 File Converter Web App

A professional, production-ready web application for converting and compressing images and PDF files. Built with Flask and modern web technologies.

## ✨ Features

- **Image Conversion**: Convert between PNG, JPG, JPEG, GIF, BMP, WebP, and TIFF formats
- **Image Compression**: Reduce image file size with adjustable quality settings
- **Image to PDF**: Convert images to PDF format
- **PDF Compression**: Compress PDF files to reduce size
- **Drag & Drop**: User-friendly drag and drop interface
- **Auto Cleanup**: Files automatically deleted after 24 hours
- **Secure**: File size limits and validation
- **Responsive**: Works on desktop and mobile devices

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd file-converter
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Create necessary folders**
```bash
mkdir uploads converted
```

5. **Setup environment variables**
```bash
cp .env.example .env
# Edit .env and set your SECRET_KEY
```

6. **Run the application**

**Development:**
```bash
export FLASK_ENV=development  # On Windows: set FLASK_ENV=development
python wsgi.py
```

**Production:**
```bash
gunicorn --bind 0.0.0.0:8000 --workers 4 wsgi:app
```

The application will be available at `http://localhost:5000` (development) or `http://localhost:8000` (production).


## 📁 Project Structure

```
file-converter/
├── app/
│   ├── __init__.py          # Application factory
│   ├── routes.py            # Route handlers
│   ├── utils.py             # Utility functions
│   └── templates/
│       └── index.html       # Frontend interface
├── uploads/                 # Temporary upload storage
├── converted/               # Converted files storage
├── requirements.txt         # Python dependencies
├── config.py               # Configuration settings
├── wsgi.py                 # WSGI entry point
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## 🔧 Configuration

### Environment Variables

- `FLASK_ENV`: Set to `production` or `development`
- `SECRET_KEY`: Secret key for Flask sessions (generate a random string)
- `MAX_CONTENT_LENGTH`: Maximum file upload size in bytes (default: 16MB)
- `FILE_RETENTION_HOURS`: Hours before auto-deleting files (default: 24)

### File Size Limits

Default maximum file size is 16MB. To change this:

1. Update `MAX_CONTENT_LENGTH` in `config.py`
2. Update `client_max_body_size` in Nginx configuration

## 🛠️ Development

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/

# Run with coverage
pytest --cov=app tests/
```

### Code Style

This project follows PEP 8 guidelines. Format code using:

```bash
pip install black flake8
black .
flake8 app/
```

## 🔒 Security Features

- File type validation
- File size limits (16MB default)
- Secure filename handling
- CSRF protection
- Automatic file cleanup
- No file execution
- Input sanitization

## 📊 Performance Optimization

- Gunicorn with multiple workers
- Efficient image processing with Pillow
- Automatic cleanup of old files
- Optimized file I/O operations
- Nginx reverse proxy for static files


## 📝 API Endpoints

### `POST /convert`
Convert or compress files

**Parameters:**
- `file`: File to convert (multipart/form-data)
- `conversion_type`: Type of conversion (`image_convert`, `image_compress`, `image_to_pdf`, `pdf_compress`)
- `output_format`: Target format (for image conversion)
- `quality`: Compression quality 1-100 (for image compression)

**Response:**
```json
{
  "success": true,
  "message": "Conversion successful",
  "filename": "converted_file.jpg",
  "file_size": "1.23 MB"
}
```

### `GET /download/<filename>`
Download converted file

### `GET /health`
Health check endpoint

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Flask framework
- Pillow for image processing
- PyPDF2 for PDF handling
- All contributors and users

## 📞 Support

For issues, questions, or contributions, please:
- Open an issue on GitHub
- Contact: me@ikbal.web.id
- Website: python.apcelix.com

---

Made with Python 🐍 and Flask 🌶️

## 👨‍💻 Author

Made with ❤️ by  [ikbal.web.id](https://ikbal.web.id)