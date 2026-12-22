# Theory and method

## Provenance tags

Each quantity is tagged with where it came from: `MEASURED`, `ASSUMED`, `DEFAULT`,
`ILLUSTRATIVE` or `SYNTHETIC`. The tags are ordered by how direct the source is:

$$\text{MEASURED} \prec \text{ASSUMED} \prec \text{DEFAULT} \prec \text{ILLUSTRATIVE} \prec \text{SYNTHETIC}$$

## Propagation rule

For a result computed from inputs with tags $t_1,\dots,t_n$ the propagated tag is

$$t = \max_i \, \rho(t_i),$$

where $\rho$ maps a tag to its rank in the order above. The result is therefore never
more direct than its least direct input. `combine` implements this; an empty input
raises `ValueError`. `requires_banner(t)` is true for `SYNTHETIC` and `ILLUSTRATIVE`,
the tags a report must flag with a warning banner.

## Uncertainty

A `Quantity` stores a value, a unit and optionally one of: a standard deviation
$\sigma \ge 0$, a list of samples, or an interval $[a, b]$ with $a \le b$. The schema does
not interpret these; it only checks they are well formed.

## Content hash

An `Assessment` carries $h = \mathrm{SHA256}(\mathrm{canon}(r))$, where $r$ is the record with
`content_hash` removed and $\mathrm{canon}$ is JSON with sorted keys, compact separators and
ASCII escaping. On validation a missing hash is filled in; a supplied hash that differs from
the recomputed one is rejected. Because the overall provenance and the timestamp are part of
$r$, changing any of them also changes $h$. The hash detects accidental or silent edits;
it is not a signature and does not prove who wrote the record.

## Structural class probabilities

When `structural_class` is given, every probability lies in $[0,1]$ and
$\left|\sum_k p_k - 1\right| \le 10^{-6}$.

## Scope

This package defines records only. It computes no structural risk and makes no statement
that any building is safe or unsafe.

## Detailed pages

- [Provenance order](theory/provenance_order.md)
- [Content hash](theory/content_hash.md)
- [Uncertainty representations](theory/uncertainty.md)
- [Schema contract](theory/schema_contract.md)
