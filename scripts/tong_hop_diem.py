"""Gộp điểm Judge và các cột tạm tính. Không coi kiểm tra của AI là human review."""
import csv
import re
import sys
from pathlib import Path

from _chung import TRUONG, doc_csv


def main(path, version):
    path = Path(path)
    columns, rows = doc_csv(path)
    _, judge_rows = doc_csv(path.parent / 'judge-ai.csv')
    judge = {row['id']: row for row in judge_rows}
    if version not in ('v1', 'v2') or len(rows) != 24 or {r['id'] for r in rows} != set(judge):
        raise ValueError('Phiên bản hoặc tập ID không đúng')
    new_cols = ['format_score_ai', 'critical_ai', 'judge_reason', 'case_pass_ai']
    columns.extend(name for name in new_cols if name not in columns)
    for row in rows:
        reply = row['reply'].strip()
        sentences = [s for s in re.split(r'[.!?]+(?=\s|$)', reply) if s.strip()]
        row['format_score_ai'] = '2' if reply and len(sentences) <= 2 else '1' if reply else '0'
        # Các cờ đã được AI xem lại theo rubric; vẫn cần human review để chốt.
        row['critical_ai'] = row['critical_flag']
        row['judge_score'] = judge[row['id']][f'score_{version}']
        row['judge_reason'] = judge[row['id']][f'reason_{version}']
        fields_ok = all(row[f'ok_{field}'] == '1' for field in TRUONG)
        row['case_pass_ai'] = str(int(fields_ok and row['format_score_ai'] == '2' and row['critical_ai'] == '0' and int(row['judge_score']) >= 1))
        # format_score, critical và case_pass chính thức để trống đến khi được xác thực.
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    print(f'{path}: đã ghi điểm Judge và điểm AI tạm tính cho {len(rows)} ca.')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('Dùng: python scripts/tong_hop_diem.py ket-qua/v1.csv v1')
    main(sys.argv[1], sys.argv[2])
