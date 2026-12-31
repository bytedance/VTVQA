from evaluator import EvalAIAnswerProcessor


def test_unseen_ocr_words_do_not_grow_the_shared_number_map(monkeypatch):
    original = EvalAIAnswerProcessor.NUMBER_MAP.copy()
    monkeypatch.setattr(EvalAIAnswerProcessor, "NUMBER_MAP", original.copy())
    processor = EvalAIAnswerProcessor()
    for i in range(100):
        assert processor(f"The TWO signs XYZ{i}") == f"2 signs xyz{i}"
    assert EvalAIAnswerProcessor().NUMBER_MAP == original
