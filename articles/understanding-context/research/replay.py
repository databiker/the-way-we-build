"""Offline assembly test. No model, network, token estimate or invented business case."""
import hashlib
import json
from pathlib import Path
import re


def build():
    text = (Path(__file__).resolve().parents[1] / 'questions.md').read_text()
    sections = {int(k): v.strip() for k, v in re.findall(
        r'^## \[#(\d+)\].*?\n(.*?)(?=^## \[|\Z)', text, re.M | re.S)}
    question = sections[431].splitlines()[0]
    constraint = next(s for s in sections[431].split('. ') if s.startswith('Record speed')).splitlines()[0]
    tool = {'name': 'read_questions', 'description': 'Read selected objectives from questions.md.',
            'input_schema': {'type': 'object', 'properties': {
                'ids': {'type': 'array', 'items': {'type': 'integer'}}}, 'required': ['ids']}}
    first = {'tools': [tool], 'messages': [{'role': 'user', 'content': question}]}
    # Fix one proposed lookup across all trials. The proposal is scripted.
    request = {'type': 'tool_use', 'id': 'trace_1', 'name': tool['name'],
               'input': {'ids': [505, 577]}}
    results = []
    for limit in (1, 2):
        returned = request['input']['ids'][:limit]
        for budget in (160, 320):
            included = []
            data = ''
            for key in returned:
                candidate = data + f'#{key} {sections[key]}\n'
                if len(candidate.encode('utf-8')) <= budget:
                    included.append(key)
                    data = candidate
            response = {'type': 'tool_result', 'tool_use_id': request['id'], 'content': data}
            second = {'tools': first['tools'], 'messages': first['messages'] + [
                {'role': 'assistant', 'content': [request]}, {'role': 'user', 'content': [response]}]}
            signature = hashlib.sha256(json.dumps(second, sort_keys=True).encode()).hexdigest()
            results.append(dict(limit=limit, byte_budget=budget, returned=returned,
                                included=included, bytes_used=len(data.encode('utf-8')),
                                second_request_sha256=signature))
    assert [row['included'] for row in results] == [[505], [505], [505], [505, 577]]
    assert len({r['second_request_sha256'] for r in results[:3]}) == 1
    # Keep the text of the evidence and the request fixed. Change first delivery only.
    early = [dict(first, system=constraint), dict(second, system=constraint)]
    late = [first, dict(second, system=constraint)]
    assert early[1] == late[1]
    assert 'system' in early[0] and 'system' not in late[0]
    return {'scope': 'Offline, scripted proposal. Bytes apply only to tool result content.',
            'trials': results, 'first_request': first, 'second_request_with_both': second,
            'timing': {'constraint_from_431': constraint, 'first_present_early': 1,
                       'first_present_late': 2, 'second_requests_equal': early[1] == late[1]}}


if __name__ == '__main__':
    print(json.dumps(build(), indent=2, ensure_ascii=False))
