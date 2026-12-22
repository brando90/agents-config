"""Offline checks for the native Copilot allowance."""
import runpy
import unittest
from pathlib import Path
from time import time

client = runpy.run_path(str(Path(__file__).with_name('copilot-rr.py')))
SCREEN = ('Active account (credentials & quota) sam (GitHub) '
          'Active account/provider usage Plan 50% used • resets in 10 days 100 / 200 AIC')


class Meter(unittest.TestCase):
    def test_meter_and_reserve(self):
        meter = client['parse_meter'](SCREEN, 'sam')
        self.assertEqual((meter['left'], meter['total']), (50, 200))
        self.assertTrue(client['usable'](meter))
        self.assertFalse(client['usable'](dict(meter, left=35)))
        state = dict(plan='student', verified=time(), meter=meter)
        self.assertNotIn('heavy', client['row'](state)['jobs'])
        with self.assertRaises(ValueError):
            client['row'](dict(state, verified=0))

    def test_no_dispatch_on_unverified_read(self):
        for screen in ('', SCREEN.replace('sam', 'samantha'), SCREEN.replace('AIC', ''),
                       SCREEN + ' Additional usage', SCREEN.replace('50%', '115%')):
            with self.assertRaises(ValueError):
                client['parse_meter'](screen, 'sam')
