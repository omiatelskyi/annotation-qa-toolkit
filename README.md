# Annotation QA Toolkit

Quality assurance for labelled datasets used in AI training and
evaluation: schema and label validation, duplicate and leakage checks,
class-balance reporting, and inter-annotator agreement (Cohen's kappa)
between two annotators — the checks a data-quality review runs before a
dataset ships.

## Usage
```python
from annotation_qa import validate_records, cohens_kappa, class_balance
records = [
    {"id": "1", "text": "pump failed at 4000 h", "label": "failure"},
    {"id": "2", "text": "valve inspection passed", "label": "normal"},
]
print(validate_records(records, allowed_labels={"failure", "normal"}))
print(class_balance(records))
print(cohens_kappa(["failure","normal","failure"], ["failure","normal","normal"]))
```

## Tests
```bash
python -m unittest discover -v
```

## Author
Oleksii Miatelskyi — AI Engineering & Reliability, Port Alberni, BC, Canada.
