import os
from flask import Blueprint, render_template, request, send_file, jsonify, current_app
from werkzeug.utils import secure_filename
from app.utils import (
    allowed_file, generate_unique_filename, convert_image, 
    compress_image, image_to_pdf, merge_pdfs, compress_pdf,
    cleanup_old_files, get_file_size
)

main = Blueprint('main', __name__)

@main.route('/')
def index():
    """Render main page"""
    return render_template('index.html')

@main.route('/convert', methods=['POST'])
def convert():
    """Handle file conversion"""
    try:
        # Cleanup old files periodically
        cleanup_old_files(current_app.config['UPLOAD_FOLDER'])
        cleanup_old_files(current_app.config['CONVERTED_FOLDER'])
        
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        conversion_type = request.form.get('conversion_type')
        output_format = request.form.get('output_format', '').lower()
        
        # Validate file
        all_extensions = current_app.config['ALLOWED_IMAGE_EXTENSIONS'] | \
                        current_app.config['ALLOWED_DOCUMENT_EXTENSIONS']
        
        if not allowed_file(file.filename, all_extensions):
            return jsonify({'success': False, 'error': 'File type not allowed'}), 400
        
        # Save uploaded file
        filename = generate_unique_filename(file.filename)
        input_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(input_path)
        
        # Determine output filename
        base_name = os.path.splitext(filename)[0]
        
        if conversion_type == 'image_convert':
            output_filename = f"{base_name}.{output_format}"
            output_path = os.path.join(current_app.config['CONVERTED_FOLDER'], output_filename)
            success, message = convert_image(input_path, output_path, output_format)
            
        elif conversion_type == 'image_compress':
            quality = int(request.form.get('quality', 85))
            output_filename = f"{base_name}_compressed.jpg"
            output_path = os.path.join(current_app.config['CONVERTED_FOLDER'], output_filename)
            success, message = compress_image(input_path, output_path, quality)
            
        elif conversion_type == 'image_to_pdf':
            output_filename = f"{base_name}.pdf"
            output_path = os.path.join(current_app.config['CONVERTED_FOLDER'], output_filename)
            success, message = image_to_pdf(input_path, output_path)
            
        elif conversion_type == 'pdf_compress':
            output_filename = f"{base_name}_compressed.pdf"
            output_path = os.path.join(current_app.config['CONVERTED_FOLDER'], output_filename)
            success, message = compress_pdf(input_path, output_path)
        
        else:
            os.remove(input_path)
            return jsonify({'success': False, 'error': 'Invalid conversion type'}), 400
        
        # Clean up input file
        os.remove(input_path)
        
        if success:
            file_size = get_file_size(output_path)
            return jsonify({
                'success': True,
                'message': message,
                'filename': output_filename,
                'file_size': file_size
            })
        else:
            return jsonify({'success': False, 'error': message}), 500
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@main.route('/download/<filename>')
def download(filename):
    """Download converted file"""
    try:
        file_path = os.path.join(current_app.config['CONVERTED_FOLDER'], secure_filename(filename))
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True, download_name=filename)
        else:
            return jsonify({'success': False, 'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@main.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200