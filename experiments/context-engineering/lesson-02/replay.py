"""Reproduce the chapter's two selection limits. No model or network required."""
import sqlite3


def replay():
    with sqlite3.connect(':memory:') as db:
        db.execute('CREATE VIRTUAL TABLE passages USING fts5(id UNINDEXED, body)')
        db.executemany('INSERT INTO passages VALUES (?, ?)', [
            ('D', 'Active counts authenticated user accounts.'),
            ('E', 'Active excludes all test accounts.'),
        ])

        def run(query, count, words):
            rows = db.execute('SELECT id, body FROM passages WHERE passages MATCH ? '
                              'ORDER BY rank, id LIMIT ?', (query, count)).fetchall()
            included = []
            for key, body in rows:
                size = len(body.split())
                if size <= words:
                    included.append((key, body))
                    words -= size
            return (''.join(k for k, _ in rows), ''.join(k for k, _ in included),
                    ' '.join(body for _, body in included))

        # Change one limit at a time, including a deliberately ineffective repair.
        cases = [('active', 1, 10), ('active', 2, 5), ('active', 2, 10),
                 ('active', 1, 20), ('active', 3, 5), ('test', 1, 10)]
        results = [run(*case) for case in cases]
        assert results[0][2] == results[1][2] == results[3][2] == results[4][2]
        assert [(r[0], r[1]) for r in results] == [
            ('D', 'D'), ('DE', 'D'), ('DE', 'DE'), ('D', 'D'), ('DE', 'D'), ('E', 'E')]
        for case, result in zip(cases, results):
            print(*case, *result, sep=' | ')


if __name__ == '__main__':
    replay()
