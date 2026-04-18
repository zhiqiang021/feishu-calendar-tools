import json
import os
import urllib.request
import urllib.parse


def call(url, method='GET', token=None, body=None):
    headers = {}
    data = None
    if token:
        headers['Authorization'] = f'Bearer {token}'
    if body is not None:
        data = json.dumps(body, ensure_ascii=False).encode('utf-8')
        headers['Content-Type'] = 'application/json; charset=utf-8'
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode('utf-8'))


access_token = os.environ['FEISHU_ACCESS_TOKEN']
calendar_id = os.environ['FEISHU_CALENDAR_ID']
event_id = os.environ['FEISHU_EVENT_ID']
quoted_calendar = urllib.parse.quote(calendar_id, safe='')
quoted_event = urllib.parse.quote(event_id, safe='')

resp = call(
    f'https://open.feishu.cn/open-apis/calendar/v4/calendars/{quoted_calendar}/events/{quoted_event}',
    method='PATCH',
    token=access_token,
    body={'reminders': [{'minutes': 40}]},
)
print(json.dumps(resp, ensure_ascii=False, indent=2))
