TELEGRAM_API_PATH="https://api.telegram.org"
GOOGLE_CALENDAR_PATH="@group.calendar.google.com"

def build_google_calendar_string(calendar_id: str) -> str:
    return calendar_id + GOOGLE_CALENDAR_PATH

def build_telegram_api_string(bot_token: str) -> str:
    return TELEGRAM_API_PATH + "/bot" + bot_token

from typing import NamedTuple, Tuple
from datetime import datetime
from datetime import timedelta
from zoneinfo import ZoneInfo

class Contest(NamedTuple):
    title: str
    platform: str
    link: str
    event_start_time: datetime
    event_end_time: datetime
    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Contest):
            return NotImplemented
        return (self.event_start_time, self.title) < (other.event_start_time, other.title)  
    

def get_datetime_range(return_dt: bool = False) -> Tuple[datetime, datetime]:
    tz = ZoneInfo("Asia/Singapore")
    today_sg = datetime.now(tz).date()
    tmr_sg_dt = datetime.combine(
        today_sg + timedelta(days=1), 
        datetime.min.time(), tzinfo=tz
    )
    day_after_sg_dt = datetime.combine(
        today_sg + timedelta(days=2),
        datetime.min.time(), tzinfo=tz
    )
    tmr_sg_dt_iso = tmr_sg_dt.isoformat()
    day_after_sg_dt_iso = day_after_sg_dt.isoformat()
    return (tmr_sg_dt, day_after_sg_dt) if return_dt else (tmr_sg_dt_iso, day_after_sg_dt_iso)

