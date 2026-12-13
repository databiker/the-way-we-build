"""Check the illustrative rankings with equal-weight reciprocal rank fusion.

The two input rankings are invented, not measured keyword or vector hits.
No embedding service, reranker or model is invoked.
"""
from collections import defaultdict
from fractions import Fraction


def fuse(*lists, offset=60):
    scores = defaultdict(Fraction)
    for ranked in lists:
        for position, passage in enumerate(ranked, start=1):
            scores[passage] += Fraction(1, offset + position)
    return scores


if __name__ == '__main__':
    words = ['Help', 'Rule']
    meaning = ['Exception', 'Rule']
    scores = fuse(words, meaning)
    assert scores['Rule'] > scores['Help'] == scores['Exception']
    for passage, score in sorted(scores.items(), key=lambda pair: -pair[1]):
        print(f'{passage}: {score} ({float(score):.5f})')
    # Without the meaning list the exception is no longer a candidate.
    keyword_only = fuse(words)
    assert 'Exception' not in keyword_only and keyword_only['Help'] > keyword_only['Rule']
