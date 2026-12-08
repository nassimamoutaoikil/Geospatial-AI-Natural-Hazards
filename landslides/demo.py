"""New educational example: not the original doctoral model or dataset."""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import balanced_accuracy_score, roc_auc_score, f1_score
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

def synthetic_data(seed=42):
    rng = np.random.default_rng(seed)
    groups = np.repeat(np.arange(30), 40)
    n = len(groups)
    x = pd.DataFrame({
        'slope_deg': rng.uniform(0, 45, n),
        'rainfall_mm': rng.uniform(300, 1200, n),
        'elevation_m': rng.uniform(100, 2100, n),
        'ndvi': rng.uniform(-0.1, 0.8, n),
        'river_distance_m': rng.uniform(0, 5000, n),
    })
    logits = (-2 + 0.09*x.slope_deg + 0.002*(x.rainfall_mm-600)
              - 1.5*x.ndvi - 0.0002*x.river_distance_m
              + rng.normal(0, 0.5, 30)[groups])
    probability = 1 / (1 + np.exp(-logits))
    y = rng.binomial(1, probability)
    return x, y, groups

def main():
    x, y, groups = synthetic_data()
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=42)
    train, test = next(splitter.split(x, y, groups))
    assert not set(groups[train]) & set(groups[test])
    models = {
        'Random Forest': RandomForestClassifier(n_estimators=150, random_state=42, class_weight='balanced'),
        'SVM': make_pipeline(StandardScaler(), SVC(class_weight='balanced', random_state=42)),
    }
    print('SYNTHETIC DATA ONLY — NOT RESEARCH RESULTS')
    for name, model in models.items():
        model.fit(x.iloc[train], y[train])
        pred = model.predict(x.iloc[test])
        score = model.predict_proba(x.iloc[test])[:, 1] if hasattr(model, 'predict_proba') else model.decision_function(x.iloc[test])
        print(f'{name}: balanced accuracy={balanced_accuracy_score(y[test], pred):.3f}; '
              f'ROC-AUC={roc_auc_score(y[test], score):.3f}; macro F1={f1_score(y[test], pred, average="macro"):.3f}')

if __name__ == '__main__':
    main()
