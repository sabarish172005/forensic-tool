from flask import Flask, request, render_template, jsonify, send_file
import os
import json
from datetime import datetime
from werkzeug.utils import secure_filename
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.hash_utils import HashValidator
from core.data_carving import DataCarver
from utils.timeline_generator import TimelineAnalyzer
from utils.metadata_extractor import MetadataExtractor

app = Flask(__name__, 
            template_folder='../frontend/templates',
            static_folder='../frontend/static')

app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['CARVED_FOLDER'] = 'web_carved'
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB max

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['CARVED_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    hashes = HashValidator.generate_hashes(filepath)
    
    return jsonify({
        'success': True,
        'filename': filename,
        'path': filepath,
        'hashes': hashes
    })

@app.route('/create_test_image', methods=['POST'])
def create_test_image():
    """Create a test disk image with sample data"""
    test_image_path = os.path.join(app.config['UPLOAD_FOLDER'], 'test_image.dd')
    
    with open(test_image_path, 'wb') as f:
        f.write(b'\x00' * 1024 * 100)
        
        # Embed fake JPEG
        f.write(b'\xFF\xD8\xFF\xE0')
        f.write(b'FAKE JPEG DATA' * 100)
        f.write(b'\xFF\xD9')
        
        f.write(b'\x00' * 1024 * 100)
        
        # Embed fake PNG
        f.write(b'\x89\x50\x4E\x47\x0D\x0A\x1A\x0A')
        f.write(b'FAKE PNG DATA' * 100)
        f.write(b'\x49\x45\x4E\x44\xAE\x42\x60\x82')
        
        f.write(b'\x00' * 1024 * 100)
    
    hashes = HashValidator.generate_hashes(test_image_path)
    
    print(f"Test image created: {test_image_path}")
    print(f"MD5: {hashes['md5']}")
    print(f"SHA256: {hashes['sha256']}")
    
    return jsonify({
        'success': True,
        'path': test_image_path,
        'hashes': hashes
    })

@app.route('/carve', methods=['POST'])
def carve_files():
    data = request.json
    image_path = data.get('image_path')
    
    if not image_path or not os.path.exists(image_path):
        return jsonify({'error': 'Invalid image path'}), 400
    
    carver = DataCarver(output_dir=app.config['CARVED_FOLDER'])
    carved_files = carver.carve_files(image_path)
    
    for file_info in carved_files:
        file_info['md5'] = HashValidator.calculate_hash(file_info['path'], 'md5')
        file_info['sha256'] = HashValidator.calculate_hash(file_info['path'], 'sha256')
    
    return jsonify({
        'success': True,
        'files': carved_files,
        'count': len(carved_files)
    })

@app.route('/analyze', methods=['POST'])
def analyze_files():
    data = request.json
    image_path = data.get('image_path')
    output_dir = data.get('output_dir', app.config['CARVED_FOLDER'])
    
    if not os.path.exists(output_dir):
        return jsonify({'error': 'Directory not found'}), 400
    
    timeline = TimelineAnalyzer.analyze_directory(output_dir)
    formatted_timeline = TimelineAnalyzer.format_timeline(timeline)
    
    metadata_list = []
    for root, dirs, files in os.walk(output_dir):
        for file in files:
            filepath = os.path.join(root, file)
            if file.lower().endswith(('.jpg', '.jpeg', '.png')):
                metadata = MetadataExtractor.extract_image_metadata(filepath)
                metadata['file'] = file
                metadata_list.append(metadata)
    
    report = {
        'image': image_path,
        'generated': datetime.now().isoformat(),
        'files': formatted_timeline,
        'metadata': metadata_list,
        'anomalies': []
    }
    
    report_path = os.path.join('reports', 'report.json')
    os.makedirs('reports', exist_ok=True)
    with open(report_path, 'w') as f:
        json.dump(report, indent=2, fp=f)
    
    print(f"Report written to {report_path}")
    
    return jsonify(report)

@app.route('/report')
def view_report():
    report_path = os.path.join('reports', 'report.json')
    if os.path.exists(report_path):
        with open(report_path, 'r') as f:
            report = json.load(f)
        return jsonify(report)
    return jsonify({'error': 'No report found'}), 404

@app.route('/carved_files')
def list_carved_files():
    files = []
    carved_dir = app.config['CARVED_FOLDER']
    
    if os.path.exists(carved_dir):
        for file in os.listdir(carved_dir):
            filepath = os.path.join(carved_dir, file)
            files.append({
                'name': file,
                'size': os.path.getsize(filepath),
                'path': filepath
            })
    
    return jsonify({'files': files})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
