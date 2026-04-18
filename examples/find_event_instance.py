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
master_event_id = os.environ['FEISHU_MASTER_EVENT_ID']
start_time = os.environ.get('FEISHU_INSTANCE_START', '1776441600')
end_time = os.environ.get('FEISHU_INSTANCE_END', '1776528000')
quoted_calendar = urllib.parse.quote(calendar_id, safe='')
quoted_master = urllib.parse.quote(master_event_id, safe='')

resp = call(
    f'https://open.feishu.cn/open-apis/calendar/v4/calendars/{quoted_calendar}/events/{quoted_master}/instances?start_time={start_time}&end_time={end_time}&page_size=50',
    token=access_token,
)
print(json.dumps(resp, ensure_ascii=False, indent=2))
