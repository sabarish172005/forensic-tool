from PIL import Image
from PIL.ExifTags import TAGS
import os

class MetadataExtractor:
    """Extract metadata from various file types"""
    
    @staticmethod
    def extract_image_metadata(image_path):
        """Extract EXIF data from images"""
        try:
            image = Image.open(image_path)
            exif_data = image._getexif()
            
            if exif_data is None:
                return {}
            
            metadata = {}
            for tag_id, value in exif_data.items():
                tag = TAGS.get(tag_id, tag_id)
                metadata[tag] = str(value)
            
            return metadata
        except Exception as e:
            return {'error': str(e)}
    
    @staticmethod
    def extract_file_metadata(file_path):
        """Extract basic file metadata"""
        try:
            stat = os.stat(file_path)
            return {
                'filename': os.path.basename(file_path),
                'size': stat.st_size,
                'created': stat.st_ctime,
                'modified': stat.st_mtime,
                'accessed': stat.st_atime,
                'extension': os.path.splitext(file_path)[1]
            }
        except Exception as e:
            return {'error': str(e)}
