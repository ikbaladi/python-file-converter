import os
import uuid
from PIL import Image
from PyPDF2 import PdfMerger, PdfReader, PdfWriter
import img2pdf
from werkzeug.utils import secure_filename
from datetime import datetime, timedelta

def allowed_file(filename, allowed_extensions):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

def generate_unique_filename(original_filename):
    """Generate unique filename to prevent collisions"""
    ext = original_filename.rsplit('.', 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex[:12]}_{secure_filename(original_filename)}"
    return unique_name

def convert_image(input_path, output_path, output_format):
    """
    Convert image to different format
    Supports: PNG, JPG, JPEG, GIF, BMP, WEBP, TIFF
    """
    try:
        with Image.open(input_path) as img:
            # Handle transparency for formats that don't support it
            if output_format.upper() in ['JPG', 'JPEG'] and img.mode in ('RGBA', 'LA', 'P'):
                # Create white background
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            
            # Convert and save
            if output_format.upper() in ['JPG', 'JPEG']:
                img.convert('RGB').save(output_path, 'JPEG', quality=95, optimize=True)
            else:
                img.save(output_path, output_format.upper(), optimize=True)
        
        return True, "Conversion successful"
    except Exception as e:
        return False, f"Error converting image: {str(e)}"

def compress_image(input_path, output_path, quality=85):
    """Compress image while maintaining reasonable quality"""
    try:
        with Image.open(input_path) as img:
            if img.mode in ('RGBA', 'LA'):
                background = Image.new('RGB', img.size, (255, 255, 255))
                background.paste(img, mask=img.split()[-1])
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            
            img.save(output_path, 'JPEG', quality=quality, optimize=True)
        
        return True, "Compression successful"
    except Exception as e:
        return False, f"Error compressing image: {str(e)}"

def image_to_pdf(input_path, output_path):
    """Convert image to PDF"""
    try:
        with open(output_path, "wb") as f:
            f.write(img2pdf.convert(input_path))
        return True, "Conversion successful"
    except Exception as e:
        return False, f"Error converting to PDF: {str(e)}"

def merge_pdfs(input_paths, output_path):
    """Merge multiple PDF files"""
    try:
        merger = PdfMerger()
        for pdf in input_paths:
            merger.append(pdf)
        merger.write(output_path)
        merger.close()
        return True, "PDFs merged successfully"
    except Exception as e:
        return False, f"Error merging PDFs: {str(e)}"

def compress_pdf(input_path, output_path):
    """Compress PDF by removing unnecessary data"""
    try:
        reader = PdfReader(input_path)
        writer = PdfWriter()
        
        for page in reader.pages:
            page.compress_content_streams()
            writer.add_page(page)
        
        with open(output_path, 'wb') as f:
            writer.write(f)
        
        return True, "PDF compressed successfully"
    except Exception as e:
        return False, f"Error compressing PDF: {str(e)}"

def cleanup_old_files(folder_path, hours=24):
    """Delete files older than specified hours"""
    try:
        now = datetime.now()
        cutoff = now - timedelta(hours=hours)
        
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)
            if os.path.isfile(file_path):
                file_time = datetime.fromtimestamp(os.path.getmtime(file_path))
                if file_time < cutoff:
                    os.remove(file_path)
    except Exception as e:
        print(f"Error during cleanup: {str(e)}")

def get_file_size(file_path):
    """Get human-readable file size"""
    size = os.path.getsize(file_path)
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{size:.2f} TB"