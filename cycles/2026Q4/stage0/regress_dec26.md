# Dec-26 regression (2026-12-08)

## 1 workbook extract vs Metal frozen model_values: PASS

- rows frozen 1213, ours 1213, frozen rows not found 0; columns compared 165 of 165; cells 200,145; mismatching columns 0

## 2 ROE fix (derived = workbook one year later): PASS

- derived roe_2022 == workbook roe_2023: 1021/1021
- derived roe_2023 == workbook roe_2024: 1094/1094
- derived roe_2024 == workbook roe_2025: 1143/1143
- derived roe_2025 == workbook roe_2026: 1158/1158

## 3 hard checks vs Metal eligibility file: PASS

- metal eligibility pass_mf2_5 vs our trigger: 55/55 agree

## 4 PPT JSON byte-equal: PASS

- files compared 25, byte-equal 25

## 5 QS score files byte-equal: PASS

- files compared 47, byte-equal 47

## 6 concall coverage vs Dec-26 text dumps: PASS

- concall coverage agrees for every stock both pulled
