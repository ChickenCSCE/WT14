import json
import sys

path = sys.argv[1] if len(sys.argv) > 1 else r'D:\WT143\kit\WT143-LocalKit\.state\local-auth-probe-result.json'
events = json.load(open(path, encoding='utf-8'))

pending = None
for event in events:
    if 'action' in event:
        pending = (event.get('action'), event.get('body_bytes'), event.get('query_keys'))
    elif 'char_response_status' in event and pending:
        action, body_bytes, query_keys = pending
        print('%s  (%sB)  %-42s body=%s  qk=%s' % (
            event['char_response_status'], event.get('response_bytes'),
            action, body_bytes, query_keys))
        pending = None
    elif 'response_status' in event and 'path' in event:
        print('auth  %s' % event.get('response_status'))
