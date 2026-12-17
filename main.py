import requests, os

from dotenv import dotenv_values
import datetime
from zoneinfo import ZoneInfo

from calendar_query import get_codeforces_events, get_atcoder_events
from tele import send_to_bot
from typing import List
from utils import Contest

def main():
    cf_events : List[Contest] = get_codeforces_events()
    at_events : List[Contest] = get_atcoder_events()
    all_events =  cf_events + at_events
    all_events.sort()
    if len(all_events) > 0:
        send_to_bot(all_events)
    else:
        print("There are no upcoming contests tomorrow")

if __name__ == '__main__':
    main()
    