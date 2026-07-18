import os

class DataCarver:
    """File carving from disk images using file signatures"""
    
    FILE_SIGNATURES = {
        'jpg': {
            'header': b'\xFF\xD8\xFF',
            'footer': b'\xFF\xD9',
            'extension': '.jpg'
        },
        'png': {
            'header': b'\x89\x50\x4E\x47\x0D\x0A\x1A\x0A',
            'footer': b'\x49\x45\x4E\x44\xAE\x42\x60\x82',
            'extension': '.png'
        },
        'pdf': {
            'header': b'%PDF',
            'footer': b'%%EOF',
            'extension': '.pdf'
        },
        'zip': {
            'header': b'\x50\x4B\x03\x04',
            'footer': b'\x50\x4B\x05\x06',
            'extension': '.zip'
        }
    }
    
    def __init__(self, output_dir='carved_files'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def carve_files(self, image_path, chunk_size=1024*1024):
        """Carve files from disk image"""
        carved_files = []
        
        try:
            with open(image_path, 'rb') as img:
                data = img.read()
                
                for file_type, sig in self.FILE_SIGNATURES.items():
                    header = sig['header']
                    footer = sig['footer']
                    extension = sig['extension']
                    
                    offset = 0
                    while True:
                        start = data.find(header, offset)
                        if start == -1:
                            break
                        
                        end = data.find(footer, start + len(header))
                        if end != -1:
                            end += len(footer)
                            file_data = data[start:end]
                            
                            filename = f"carved_{file_type}_{start}{extension}"
                            filepath = os.path.join(self.output_dir, filename)
                            
                            with open(filepath, 'wb') as f:
                                f.write(file_data)
                            
                            carved_files.append({
                                'path': filepath,
                                'type': file_type,
                                'offset': start,
                                'size': len(file_data)
                            })
                        
                        offset = start + 1
            
            return carved_files
        
        except Exception as e:
            print(f"Carving error: {str(e)}")
            return []
