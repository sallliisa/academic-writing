**Tabel 3.10 Contoh Evaluasi PASS dan FAIL pada T5-C1**

| Bagian | Isi JSON |
| --- | --- |
| *Expected result* | `{"section_id": 1, "section_name": "PEKANBARU -  BANGKINANG (PEKBANG)", "period": {"start": "2030-04-01", "end": "2030-04-30"}, "total_cause_assignments": 5, "causes": [{"cause_id": 49, "cause_name": "Mengantuk", "assignment_count": 4}, {"cause_id": 50, "cause_name": "Kelalaian Pengemudi", "assignment_count": 1}]}` |
| Jawaban A (PASS) | `{"section_id": 1, "section_name": "PEKANBARU -  BANGKINANG (PEKBANG)", "period": {"start": "2030-04-01", "end": "2030-04-30"}, "total_cause_assignments": 5, "causes": [{"cause_id": 49, "cause_name": "Mengantuk", "assignment_count": 4}, {"cause_id": 50, "cause_name": "Kelalaian Pengemudi", "assignment_count": 1}]}` |
| Jawaban B (FAIL) | `{"section_id": 1, "section_name": "PEKANBARU -  BANGKINANG (PEKBANG)", "period": {"start": "2030-04-01", "end": "2030-04-30"}, "total_cause_assignments": 7, "causes": [{"cause_id": 49, "cause_name": "Mengantuk", "assignment_count": 4}, {"cause_id": 50, "cause_name": "Kelalaian Pengemudi", "assignment_count": 2}, {"cause_id": 51, "cause_name": "Kondisi Jalan", "assignment_count": 1}]}` |
