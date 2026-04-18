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
timezone = os.environ.get('FEISHU_TIMEZONE', 'Asia/Shanghai')
quoted_calendar = urllib.parse.quote(calendar_id, safe='')

body = {
    'summary': '示例重复日程',
    'description': '请按需改成自己的业务内容',
    'start_time': {'timestamp': '1776499200', 'timezone': timezone},
    'end_time': {'timestamp': '1776502800', 'timezone': timezone},
    'reminders': [{'minutes': 30}],
    'recurrence': 'FREQ=WEEKLY;INTERVAL=1;BYDAY=MO',
}

resp = call(
    f'https://open.feishu.cn/open-apis/calendar/v4/calendars/{quoted_calendar}/events',
    method='POST',
    token=access_token,
    body=body,
)
print(json.dumps(resp, ensure_ascii=False, indent=2))
