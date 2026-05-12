from src.baseline import RuleBasedRemediationRouter
from src.data_generator import generate_synthetic_host_events
from src.evaluation import evaluate_model
from src.model import build_adaptive_router
from src.preprocessing import make_train_test_split


def test_data_generator_shape_and_target():
    df = generate_synthetic_host_events(n_samples=100, random_state=7)
    assert len(df) == 100
    assert "safe_to_auto_remediate" in df.columns
    assert set(df["safe_to_auto_remediate"].unique()).issubset({0, 1})


def test_baseline_predicts_binary_labels():
    df = generate_synthetic_host_events(n_samples=120, random_state=8)
    x_train, x_test, y_train, _ = make_train_test_split(df, random_state=8)
    model = RuleBasedRemediationRouter().fit(x_train, y_train)
    preds = model.predict(x_test)
    assert len(preds) == len(x_test)
    assert set(preds).issubset({0, 1})


def test_adaptive_model_runs_end_to_end():
    df = generate_synthetic_host_events(n_samples=250, random_state=9)
    x_train, x_test, y_train, y_test = make_train_test_split(df, random_state=9)
    model = build_adaptive_router(random_state=9)
    model.fit(x_train, y_train)
    result = evaluate_model(model, x_test, y_test)
    assert 0.0 <= result.accuracy <= 1.0
    assert 0.0 <= result.false_auto_rate <= 1.0
