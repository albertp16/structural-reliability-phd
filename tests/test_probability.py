"""Module 2 - probability of events and rules."""
import pytest

import strel
from strel.probability import Event, posterior_distribution


def test_bulldozer_sample_space():
    # Module 2, sample problem: 3 dozers, P(exactly 1 operational) = 3/8
    S = Event({"OOO", "OON", "ONO", "NOO", "ONN", "NON", "NNO", "NNN"})
    one_op = Event({"ONN", "NON", "NNO"})
    assert one_op.probability(of=S) == pytest.approx(3 / 8)


def test_event_algebra():
    S = Event(range(1, 7))
    A = Event({1, 2, 3, 4})
    B = Event({3, 4, 5, 6})
    assert (A & B) == Event({3, 4})
    assert (A | B) == S
    assert A.complement(S) == Event({5, 6})
    assert not A.is_disjoint(B)
    assert Event({1, 2}).is_disjoint(Event({3, 4}))


def test_addition_rule_not_mutually_exclusive():
    # Example 2.17 figures: P(E1)=.75, P(E2)=.50, P(E1 E2)=.40
    assert strel.addition_rule(0.75, 0.50, 0.40) == pytest.approx(0.85)


def test_conditional_probability_example_2_17():
    # P(E1 | E2) = P(E1 E2) / P(E2) = 0.40 / 0.50
    assert strel.conditional_probability(0.40, 0.50) == pytest.approx(0.80)


def test_multiplication_rule_independent():
    # Example 2.16: union of three independent strikes, via complements
    pa, pb, pc = 0.03, 0.05, 0.05
    none = strel.multiplication_rule(1 - pa, 1 - pb, 1 - pc)
    p_strike = 1 - none
    assert p_strike == pytest.approx(0.1246, abs=1e-3)


def test_independence_check():
    assert strel.are_independent(0.5, 0.4, 0.2)
    assert not strel.are_independent(0.5, 0.4, 0.3)


def test_total_probability_and_bayes():
    # Disease-style partition: P(E)=[0.6,0.3,0.1], P(A|E)=[0.01,0.03,0.10]
    cond = [0.01, 0.03, 0.10]
    prior = [0.6, 0.3, 0.1]
    pa = strel.total_probability(cond, prior)
    assert pa == pytest.approx(0.006 + 0.009 + 0.010)
    post = posterior_distribution(cond, prior)
    assert sum(post) == pytest.approx(1.0)
    # posterior of the third (rarest but most likely to cause A)
    assert strel.bayes(cond, prior, 2) == pytest.approx(0.010 / pa)


def test_total_probability_requires_valid_partition():
    with pytest.raises(ValueError):
        strel.total_probability([0.5, 0.5], [0.6, 0.6])
