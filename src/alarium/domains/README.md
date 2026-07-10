# Domain implementations

Create one subpackage per validated domain and market family, for example:

```text
domains/
└── sports/
    └── basketball_moneyline/
        ├── features.py
        ├── model.py
        ├── calibrator.py
        ├── model_card.md
        └── tests/
```

A domain implementation must satisfy `forecasting.interfaces.Forecaster`, register through
`ForecasterRegistry`, and ship a model card plus walk-forward validation report. Sharing generic
utilities is encouraged; sharing unverified assumptions across domains is not.
