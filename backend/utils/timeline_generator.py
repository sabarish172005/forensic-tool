import os
from datetime import datetime

class TimelineAnalyzer:
    """Generate forensic timeline from file metadata"""
    
    @staticmethod
    def analyze_directory(directory_path):
        """Create timeline from directory"""
        timeline = []
        
        for root, dirs, files in os.walk(directory_path):
            for file in files:
                filepath = os.path.join(root, file)
                try:
                    stat = os.stat(filepath)
                    
                    timeline.append({
                        'path': filepath,
                        'created': datetime.fromtimestamp(stat.st_ctime),
                        'modified': datetime.fromtimestamp(stat.st_mtime),
                        'accessed': datetime.fromtimestamp(stat.st_atime),
                        'size': stat.st_size
                    })
                except Exception as e:
                    continue
        
        timeline.sort(key=lambda x: x['modified'], reverse=True)
        return timeline
    
    @staticmethod
    def format_timeline(timeline):
        """Format timeline for display"""
        formatted = []
        for entry in timeline:
            formatted.append({
                'file': os.path.basename(entry['path']),
                'path': entry['path'],
                'created': entry['created'].strftime('%Y-%m-%d %H:%M:%S'),
                'modified': entry['modified'].strftime('%Y-%m-%d %H:%M:%S'),
                'accessed': entry['accessed'].strftime('%Y-%m-%d %H:%M:%S'),
                'size': f"{entry['size']:,} bytes"
            })
        return formatted
