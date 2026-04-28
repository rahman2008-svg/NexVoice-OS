"""
NexVoice AI OS - File Manager Tool
Manage files and directories through voice commands
"""

import os
import shutil
from pathlib import Path
from datetime import datetime

class FileManagerTool:
    """Voice-controlled file manager"""

    def __init__(self, base_path: str = None):
        self.base_path = Path(base_path or os.getcwd())

    def execute(self, text: str) -> str:
        """Process file manager commands"""
        text = text.lower()

        if "list" in text or "show" in text or "files" in text:
            return self.list_files()
        elif "create folder" in text or "make directory" in text:
            return self.create_folder(text)
        elif "delete" in text or "remove" in text:
            return self.delete_item(text)
        elif "size" in text:
            return self.get_size(text)
        else:
            return self.list_files()

    def list_files(self, path: str = None) -> str:
        """List files in directory"""
        target = Path(path) if path else self.base_path

        if not target.exists():
            return f"Directory not found: {target}"

        items = []
        try:
            for item in target.iterdir():
                item_type = "📁" if item.is_dir() else "📄"
                size = ""
                if item.is_file():
                    size_bytes = item.stat().st_size
                    size = f" ({self._format_size(size_bytes)})"
                items.append(f"{item_type} {item.name}{size}")

            if not items:
                return f"Directory '{target}' is empty."

            return f"Contents of {target}:
" + "\n".join(items[:20])  # Limit to 20 items

        except PermissionError:
            return f"Permission denied: {target}"

    def create_folder(self, text: str) -> str:
        """Create a new folder"""
        # Extract folder name
        words = text.split()
        for i, word in enumerate(words):
            if word in ["folder", "directory"] and i + 1 < len(words):
                folder_name = words[i + 1]
                new_path = self.base_path / folder_name
                try:
                    new_path.mkdir(parents=True, exist_ok=True)
                    return f"Created folder: {new_path}"
                except Exception as e:
                    return f"Error creating folder: {e}"
        return "Please specify a folder name."

    def delete_item(self, text: str) -> str:
        """Delete a file or folder"""
        return "Delete operation requires confirmation. Please use the file manager interface directly."

    def get_size(self, text: str) -> str:
        """Get file or folder size"""
        return "Size calculation requires specific file path."

    def _format_size(self, size_bytes: int) -> str:
        """Format bytes to human readable"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f} TB"
