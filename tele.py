import os
from typing import List

import requests
from dotenv import dotenv_values
from utils import Contest, build_telegram_api_string, get_datetime_range
from html import escape
import json

config = {**dotenv_values(".env"), **os.environ}

def tele_time(dt, fmt='t'):
    assert dt.utcoffset() is not None, "Expected timezone-aware datetime"
    return f'<tg-time unix="{int(dt.timestamp())}" format="{fmt}">{dt:%I:%M %p}</tg-time>'
    
def send_to_bot(contest: List[Contest]):
    day_dt, _ = get_datetime_range(return_dt = True)
    
    text = [
    '📢 <b>Upcoming Contests Tomorrow </b>',
    '',
    f'📅 {day_dt:%A, %d %B %Y}',
    ''
    ]
    
    for c in contest:
        text.extend([
            f'<b>{escape(c.title)}</b>',
            f'- {tele_time(c.event_start_time)} - {tele_time(c.event_end_time)}',
            f'- <a href="{escape(c.link)}">Contest Page</a>',
            ''
        ])
    
    text.append('do join if you are free :)')   
    
    response = requests.post(
        f'{build_telegram_api_string(config['TELEGRAM_BOT_TOKEN'])}/sendMessage',
        data = {
            'chat_id' : config['TELEGRAM_CHAT_ID'],
            'text': '\n'.join(text),
            'parse_mode' : 'HTML',
            'link_preview_options': json.dumps({'is_disabled': True})
        },
        timeout=15
    )
    print(response.json())
    response.raise_for_status()