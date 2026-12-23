"""Smoke test for the app. Run with: pytest test_app.py"""

from streamlit.testing.v1 import AppTest


def test_predictions():
    app = AppTest.from_file("app.py", default_timeout=180).run()
    assert not app.exception
    for rating in (None, 0, 1, 5):
        if rating is not None:
            for slider in app.select_slider:
                # Baggage handling has no "not rated" option.
                slider.set_value(max(rating, 1) if slider.label == "Baggage handling" else rating)
        app.button[0].click().run()
        assert not app.exception
        assert app.success or app.warning
