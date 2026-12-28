#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["anthropic>=1"]
# ///
"""Run the code printed on website/schema.md on made-up replies built with Anthropic's own types. Calls no API."""
import re
from pathlib import Path

from anthropic.types import Message
from anthropic.types.messages import MessageBatchIndividualResponse

page = (Path(__file__).resolve().parents[1] / 'website/schema.md').read_text(encoding='utf-8')
code = {}
exec(re.search(r'```python\n(import json.*?)```', page, re.S).group(1), code)


def reply(stop, *texts):
    return {'id': 'msg_1', 'type': 'message', 'role': 'assistant', 'model': 'claude-opus-5-6', 'stop_reason': stop,
            'stop_sequence': None, 'usage': {'input_tokens': 9, 'output_tokens': 9},
            'content': [{'type': 'text', 'text': t} for t in texts]}


FAILED = 'schema_enforcement_failed'
CASES = {
    'yes': (reply('end_turn', '{"cancel": true}'), True),
    'no': (reply('end_turn', '{"cancel": false}'), False),
    'last text block': (reply('end_turn', 'Looking.', '{"cancel": true}'), True),
    'failed, empty': (reply(FAILED), None),
    'failed, cut short': (reply(FAILED, '{"cancel": tr'), None),
    'failed, but readable': (reply(FAILED, '{"cancel": false}'), None),
    'out of tokens': (reply('max_tokens', '{"can'), None),
    'end_turn, empty': (reply('end_turn'), None),
    'end_turn, cut short': (reply('end_turn', '{"cancel"'), None),
    'wrong type': (reply('end_turn', '{"cancel": "false"}'), None),
    'wrong key': (reply('end_turn', '{"stop": true}'), None),
    'not an object': (reply('end_turn', 'true'), None),
}
rows = [MessageBatchIndividualResponse.construct(custom_id=k, result={'type': 'succeeded', 'message': m}) for k, (m, _) in CASES.items()]
rows.append(MessageBatchIndividualResponse.construct(custom_id='expired', result={'type': 'expired'}))
batch = code['read_batch'](rows, 'cancel')
bad = [k for k, (m, want) in CASES.items() if code['read_flag'](Message.construct(**m), 'cancel') is not want or batch[k] is not want]
if batch['expired'] is not None:
    bad.append('expired')
print(f'{len(CASES) + 1} cases', 'WRONG: ' + ', '.join(bad) if bad else 'all ok')
raise SystemExit(bool(bad))
