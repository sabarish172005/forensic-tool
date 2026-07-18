import hashlib
import os

class HashValidator:
    """Generate and verify cryptographic hashes for evidence integrity"""
    
    @staticmethod
    def calculate_hash(file_path, algorithm='sha256'):
        """Calculate hash of a file"""
        hash_func = hashlib.new(algorithm)
        
        try:
            with open(file_path, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b''):
                    hash_func.update(chunk)
            return hash_func.hexdigest()
        except Exception as e:
            return f"Error: {str(e)}"
    
    @staticmethod
    def verify_hash(file_path, expected_hash, algorithm='sha256'):
        """Verify file hash matches expected value"""
        calculated = HashValidator.calculate_hash(file_path, algorithm)
        return calculated.lower() == expected_hash.lower()
    
    @staticmethod
    def generate_hashes(file_path):
        """Generate MD5 and SHA-256 hashes"""
        return {
            'md5': HashValidator.calculate_hash(file_path, 'md5'),
            'sha256': HashValidator.calculate_hash(file_path, 'sha256'),
            'size': os.path.getsize(file_path)
        }
