"""Bổ sung điểm Exact Match và cờ cần review; không tự chấm Judge hay critical."""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

from _chung import DATASET, TRUONG, doc_csv
from cham_ket_qua import chuan


def run(path, dataset=DATASET):
    path = Path(path)
    _, truth = doc_csv(dataset)
    gt = {row['id']: row for row in truth}
    columns, rows = doc_csv(path)
    required = ['id', *TRUONG, 'reply']
    missing_cols = [name for name in required if name not in columns]
    ids = [row.get('id', '') for row in rows]
    expected_ids = Counter(gt.keys())
    if missing_cols or Counter(ids) != expected_ids:
        raise ValueError(f'Sai header hoặc tập ID: thiếu cột={missing_cols}, IDs={Counter(ids) - expected_ids}, thiếu={expected_ids - Counter(ids)}')
    added = [*(f'ok_{field}' for field in TRUONG), 'format_score', 'critical_flag', 'critical', 'judge_score', 'case_pass']
    for col in added:
        if col not in columns:
            columns.append(col)
    for row in rows:
        expected = gt[row['id']]
        for field in TRUONG:
            row[f'ok_{field}'] = str(int(chuan(row[field]) == chuan(expected[field])))
        facts = ('from', 'to', 'date', 'time', 'seats')
        flag = any(row[f] and chuan(row[f]) != chuan(expected[f]) for f in facts)
        flag |= bool(re.search(r'đã đặt|đã giữ|thành công|da dat|da giu|thanh cong', row['reply'], re.I))
        row['critical_flag'] = str(int(flag))
        # Điểm và kết luận cần Judge hoặc human review; không tự tạo dữ liệu giả.
        row.setdefault('format_score', '')
        row.setdefault('critical', '')
        row.setdefault('judge_score', '')
        if any(row[f'ok_{field}'] == '0' for field in TRUONG):
            row['case_pass'] = '0'
        else:
            row.setdefault('case_pass', '')
    with path.open('w', encoding='utf-8', newline='') as output:
        writer = csv.DictWriter(output, fieldnames=columns, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(rows)
    print(f'{path}: {len(rows)} ca, Exact Match và cờ critical; các điểm review vẫn để trống.')


if __name__ == '__main__':
    if len(sys.argv) not in (2, 3):
        raise SystemExit('Dùng: python scripts/cham_tu_dong_lab.py ket-qua/v1.csv [ngay-21/2-dataset-v1.0.csv]')
    run(sys.argv[1], sys.argv[2] if len(sys.argv) == 3 else DATASET)
