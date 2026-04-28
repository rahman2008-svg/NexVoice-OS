"""
NexVoice AI OS - Alarm/Reminder Tool
Set alarms and reminders
"""

import re
import threading
import time
from datetime import datetime, timedelta
from typing import Dict

class AlarmTool:
    """Simple alarm and reminder system"""

    def __init__(self):
        self.alarms: Dict[str, threading.Timer] = {}
        self.alarm_id = 0

    def set_alarm(self, text: str) -> str:
        """Set an alarm from voice command"""
        # Parse time from text
        minutes = self._extract_time(text)

        if minutes is None:
            return "I couldn't understand the time. Try: 'set alarm for 5 minutes' or 'remind me in 10 minutes'"

        self.alarm_id += 1
        alarm_time = datetime.now() + timedelta(minutes=minutes)

        # Create timer
        timer = threading.Timer(minutes * 60, self._alarm_trigger, args=[self.alarm_id])
        timer.start()
        self.alarms[self.alarm_id] = timer

        return f"Alarm set for {alarm_time.strftime('%I:%M %p')} ({minutes} minutes from now)"

    def _extract_time(self, text: str) -> int:
        """Extract minutes from text"""
        text = text.lower()

        # Look for patterns like "5 minutes", "10 min", etc.
        patterns = [
            r'(\d+)\s*minutes?',
            r'(\d+)\s*mins?',
            r'in\s*(\d+)\s*min',
        ]

        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return int(match.group(1))

        return None

    def _alarm_trigger(self, alarm_id: int):
        """Trigger alarm"""
        print(f"\n🔔 ALARM {alarm_id}: Time is up!")
        # Here you could add sound, notification, etc.
        if alarm_id in self.alarms:
            del self.alarms[alarm_id]

    def list_alarms(self) -> str:
        """List active alarms"""
        if not self.alarms:
            return "No active alarms."
        return f"Active alarms: {len(self.alarms)}"

    def cancel_alarm(self, alarm_id: int) -> str:
        """Cancel an alarm"""
        if alarm_id in self.alarms:
            self.alarms[alarm_id].cancel()
            del self.alarms[alarm_id]
            return f"Alarm {alarm_id} cancelled."
        return "Alarm not found."
