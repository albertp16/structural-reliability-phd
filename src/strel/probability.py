"""Probability of events: set algebra and the probability rules (CIV563D Module 2).

Two layers are provided:

1. :class:`Event` - a thin wrapper over Python ``frozenset`` giving textbook
   notation for union (``|``), intersection (``&``), complement (``~``) and the
   subset / disjoint tests, so sample-space problems read like Module 2.
2. Free functions for the probability *rules*: addition, multiplication,
   conditional probability, total probability and Bayes' theorem.
"""
from __future__ import annotations

from typing import Hashable, Iterable, Mapping, Sequence

__all__ = [
    "Event",
    "addition_rule",
    "addition_rule_three",
    "conditional_probability",
    "multiplication_rule",
    "are_independent",
    "total_probability",
    "bayes",
    "complement",
]


class Event:
    """A set of sample points, with set-algebra operators for Module 2.

    >>> S = Event({"OOO", "OON", "ONO", "NOO", "ONN", "NON", "NNO", "NNN"})
    >>> one_operational = Event({"ONN", "NON", "NNO"})
    >>> one_operational.probability(of=S)        # equally likely outcomes
    0.375
    """

    __slots__ = ("points",)

    def __init__(self, points: Iterable[Hashable] = ()):
        self.points = frozenset(points)

    # -- set algebra ------------------------------------------------------- #
    def union(self, other: "Event") -> "Event":
        return Event(self.points | other.points)

    def intersection(self, other: "Event") -> "Event":
        return Event(self.points & other.points)

    def complement(self, universe: "Event") -> "Event":
        """Complement within a universal set ``universe`` (the sample space)."""
        return Event(universe.points - self.points)

    def is_subset(self, other: "Event") -> bool:
        return self.points <= other.points

    def is_disjoint(self, other: "Event") -> bool:
        """True when the two events are mutually exclusive (empty intersection)."""
        return self.points.isdisjoint(other.points)

    # -- operators --------------------------------------------------------- #
    __or__ = union
    __and__ = intersection

    def __sub__(self, other: "Event") -> "Event":
        return Event(self.points - other.points)

    def __len__(self) -> int:
        return len(self.points)

    def __iter__(self):
        return iter(self.points)

    def __contains__(self, item) -> bool:
        return item in self.points

    def __eq__(self, other) -> bool:
        return isinstance(other, Event) and self.points == other.points

    def __hash__(self) -> int:
        return hash(self.points)

    def __repr__(self) -> str:
        return f"Event({set(self.points)})"

    # -- probability ------------------------------------------------------- #
    def probability(self, of: "Event", weights: Mapping[Hashable, float] | None = None) -> float:
        """Probability of this event within sample space ``of``.

        With no ``weights`` the outcomes are assumed equally likely. ``weights``
        gives the probability of each individual sample point.
        """
        if weights is None:
            return len(self.points & of.points) / len(of.points)
        return sum(weights[p] for p in (self.points & of.points))


# --------------------------------------------------------------------------- #
# Probability rules
# --------------------------------------------------------------------------- #
def complement(p: float) -> float:
    r"""Probability of the complementary event, :math:`P(\bar E) = 1 - P(E)`."""
    _check(p, "P(E)")
    return 1.0 - p


def addition_rule(p_a: float, p_b: float, p_ab: float = 0.0) -> float:
    r"""``P(A ∪ B) = P(A) + P(B) - P(A ∩ B)``.

    For mutually exclusive events pass ``p_ab=0`` (the default).
    """
    for v in (p_a, p_b, p_ab):
        _check(v, "probability")
    return p_a + p_b - p_ab


def addition_rule_three(
    p_a: float,
    p_b: float,
    p_c: float,
    p_ab: float = 0.0,
    p_ac: float = 0.0,
    p_bc: float = 0.0,
    p_abc: float = 0.0,
) -> float:
    """Inclusion-exclusion for three events ``P(A ∪ B ∪ C)`` (Module 2)."""
    return p_a + p_b + p_c - p_ab - p_ac - p_bc + p_abc


def conditional_probability(p_ab: float, p_b: float) -> float:
    r"""Conditional probability :math:`P(A\mid B) = P(A\cap B)/P(B)`."""
    if p_b <= 0:
        raise ValueError("P(B) must be positive to condition on B")
    return p_ab / p_b


def multiplication_rule(*probs: float, independent: bool = False) -> float:
    r"""Probability of a joint occurrence.

    With ``independent=True`` and marginal probabilities, returns the product
    :math:`\prod P(E_i)`. Otherwise pass already-conditioned factors, e.g.
    ``multiplication_rule(P(A), P(B|A))`` for ``P(A ∩ B)``.
    """
    out = 1.0
    for p in probs:
        _check(p, "probability")
        out *= p
    return out


def are_independent(p_a: float, p_b: float, p_ab: float, tol: float = 1e-9) -> bool:
    r"""Test statistical independence: ``P(A ∩ B) == P(A) P(B)``."""
    return abs(p_ab - p_a * p_b) <= tol


def total_probability(p_a_given: Sequence[float], p_partition: Sequence[float]) -> float:
    r"""Theorem of total probability.

    ``P(A) = sum_i P(A | E_i) P(E_i)`` over a mutually-exclusive,
    collectively-exhaustive partition ``{E_i}`` (Module 2, Examples 2.24-2.25).
    """
    if len(p_a_given) != len(p_partition):
        raise ValueError("conditional and partition lists must be the same length")
    s = sum(p_partition)
    if abs(s - 1.0) > 1e-6:
        raise ValueError(f"partition probabilities must sum to 1 (got {s:g})")
    return float(sum(a * e for a, e in zip(p_a_given, p_partition)))


def bayes(
    p_a_given: Sequence[float],
    p_partition: Sequence[float],
    index: int,
) -> float:
    r"""Bayes' theorem: posterior probability of partition element ``index``.

    ``P(E_k | A) = P(A | E_k) P(E_k) / sum_i P(A | E_i) P(E_i)``.

    Returns the updated (posterior) probability of ``E_index`` given that the
    evidence event ``A`` has occurred.
    """
    denom = total_probability(p_a_given, p_partition)
    if denom == 0:
        raise ValueError("evidence has zero probability; posterior undefined")
    return (p_a_given[index] * p_partition[index]) / denom


def posterior_distribution(
    p_a_given: Sequence[float],
    p_partition: Sequence[float],
) -> list[float]:
    """Full posterior distribution over the partition given the evidence."""
    return [bayes(p_a_given, p_partition, i) for i in range(len(p_partition))]


def _check(p: float, name: str) -> None:
    if not 0.0 <= p <= 1.0:
        raise ValueError(f"{name} must be in [0, 1], got {p}")
