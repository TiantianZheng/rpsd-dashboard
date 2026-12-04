from datetime import date
from pathlib import Path
import unittest
from streamlit.testing.v1 import AppTest


class DashboardTests(unittest.TestCase):
    def test_reviews_filters_views_and_missing_analysis(self):
        app = AppTest.from_file(str(Path(__file__).with_name('app.py')), default_timeout=30).run()
        def check():
            self.assertFalse(app.exception, [e.message for e in app.exception])
        check()
        self.assertEqual(app.radio(key='view').value, 'Cards')
        self.assertEqual(len([e for e in app.expander if e.label == 'Analysis details']), 6)
        app.selectbox(key='feed_page').set_value(2).run()
        check()
        app.radio(key='view').set_value('Table').run()
        check()
        self.assertEqual(len(app.dataframe[0].value), 399)
        app.selectbox(key='source_filter').set_value('Yelp').run()
        check()
        self.assertEqual(len(app.dataframe[0].value), 175)
        app.text_input(key='search').set_value('no-such-record-123456789').run()
        check()
        self.assertTrue(any('No matching reviews' in e.value for e in app.markdown))
        app.button(key='reset').click().run()
        check()
        self.assertEqual(len(app.dataframe[0].value), 399)
        app.selectbox(key='severity_filter').set_value('High').run()
        check()
        self.assertEqual(len(app.dataframe[0].value), 19)
        app.selectbox(key='severity_filter').set_value('Unclassified').run()
        app.selectbox(key='measure').set_value('Average sentiment score').run()
        check()
        self.assertEqual(len(app.dataframe[0].value), 29)
        self.assertTrue(app.dataframe[0].value.sentiment_label.eq('Unclassified').all())
        app.button(key='reset').click().run()
        app.selectbox(key='measure').set_value('Share of reviews').run()
        app.date_input(key='reporting_dates').set_value((date(2026, 1, 1), date(2026, 10, 28))).run()
        check()
        self.assertEqual(len(app.dataframe[0].value), 72)
        app.radio(key='view').set_value('Cards').run()
        check()
        self.assertEqual(app.selectbox(key='feed_page').value, 1)


if __name__ == '__main__':
    unittest.main()
