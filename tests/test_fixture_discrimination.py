"""Synthetic controls: distinct labels are not distinct stimuli."""
import unittest

def fixture_states(seed, count):
    mask = (1 << 64) - 1
    state = seed * 0x9E3779B97F4A7C15 & mask
    for _ in range(count):
        state ^= state << 13 & mask
        state ^= state >> 7
        state ^= state << 17 & mask
        yield state

class FixtureDiscriminationTests(unittest.TestCase):
    def test_zero_state_cannot_make_distinct_samples(self):
        self.assertEqual(set(fixture_states(0, 200 * 512)), {0})

    def test_nonzero_comparator_has_distinct_states(self):
        self.assertEqual(len(set(fixture_states(1, 200))), 200)

    def test_labels_do_not_certify_stimulus_distinction(self):
        observations = {str(i): (0, 0) for i in range(200)}
        self.assertEqual(len(observations), 200)
        self.assertEqual(len(set(observations.values())), 1)
