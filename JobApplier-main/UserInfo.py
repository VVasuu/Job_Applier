from typing import TypedDict, List, Dict, Any

class user_info:
    def __init__(self):
        self.name: str = ""
        self.isLoggedIn: bool = False
        self.current_url: str = ""
        self.job_keywords: List[str] = []
        self.job_description: str = ""
        self.resume_text: str = ""
        self.resume_links: List[str] = []
        self.resume_path: str = ""
        self.metadata: Dict[str, Any] = None
        self.selected_tools:List[Dict] = []
        self.call_history: str = ""

# Create a single instance to be used throughout the application
UserInfo = user_info()

