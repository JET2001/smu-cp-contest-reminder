from utils import build_google_calendar_string, build_telegram_api_string, Contest, get_datetime_range

from typing import List
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

import requests, os

from dotenv import dotenv_values
from datetime import datetime
config = {**dotenv_values(".env"), **os.environ}

def get_codeforces_events() -> List[Contest]:
    global config
    SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    try:
        service = build("calendar", "v3", credentials = creds)
        time_min, time_max = get_datetime_range()
        print(time_min, time_max)
        events_result = (
            service.events()
            .list(
                calendarId=build_google_calendar_string(config['CODEFORCES_CALENDAR_ID']),
                timeMin=time_min,
                timeMax=time_max,
                maxResults=10,
                singleEvents=True,
                orderBy="startTime"
            )
            .execute()
        )
        events = events_result.get('items', [])
        CONTEST_WHITELIST = [
            'Div. 2', 
            'Div. 1 + Div. 2', 
            'Div. 3', 
            'Div. 4', 
            'Good Bye', 
            'Hello'
        ]
        if not events:
            return []
        cf_events = []
        get_link = lambda x : x.split('\n')[0].lstrip('Link: ').rstrip()
        for event in events:
            for fragment in CONTEST_WHITELIST: 
                if fragment in event['summary']:
                    cf_events.append(
                        Contest(
                            title = event['summary'],
                            platform = 'Codeforces',
                            link = get_link(event['description']),
                            event_start_time = datetime.fromisoformat(event['start']['dateTime']),
                            event_end_time = datetime.fromisoformat(event['end']['dateTime'])
                        )
                    )
        return cf_events
    except HttpError as error:
        print(error)

def get_atcoder_events() -> List[Contest]:
    global config
    SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    try:
        service = build("calendar", "v3", credentials = creds)
        time_min, time_max = get_datetime_range()
        print(time_min, time_max)
        events_result = (
            service.events()
            .list(
                calendarId=build_google_calendar_string(config['ATCODER_CALENDAR_ID']),
                timeMin=time_min,
                timeMax=time_max,
                maxResults=10,
                singleEvents=True,
                orderBy="startTime"
            )
            .execute()
        )
        events = events_result.get('items', [])
        CONTEST_WHITELIST = [
            'AtCoder Beginner Contest', 
            'AtCoder Regular Contest--', 
            'Atcoder Regular Contest', 
        ]
        if not events:
            return []
        atcoder_events = []
        get_link = lambda x : x.split('\n')[0].lstrip('Link: ').rstrip()
        for event in events:
            for fragment in CONTEST_WHITELIST: 
                if fragment in event['summary']:
                    atcoder_events.append(
                        Contest(
                            title = event['summary'],
                            platform = 'Atcoder',
                            link = get_link(event['description']),
                            event_start_time = datetime.fromisoformat(event['start']['dateTime']),
                            event_end_time = datetime.fromisoformat(event['end']['dateTime'])
                        )
                    )
        return atcoder_events
    except HttpError as error:
        print(error)
