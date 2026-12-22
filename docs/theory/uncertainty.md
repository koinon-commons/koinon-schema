# Uncertainty representations

`Quantity` can carry three kinds of uncertainty information. At most one is typical, but the
schema allows several at once.

| Field | Meaning | Checked by the schema |
|---|---|---|
| `std_dev` | spread of the estimate, in the unit of `value` | $\sigma \ge 0$ |
| `samples` | draws that represent the uncertainty, in the unit of `value` | list is not empty |
| `interval` | lower and upper bound, in the unit of `value` | $a \le b$ |

## Standard deviation

A standard deviation $\sigma$ summarises the spread of an estimate. In the vocabulary of the
*Guide to the expression of uncertainty in measurement* (JCGM 100:2008), a standard
uncertainty is an uncertainty expressed as a standard deviation. The field `std_dev` is
named after the statistic; the package does not say whether it is a standard uncertainty of a
measurement, a posterior spread or a sampling spread. State that in `source_note`.

## Samples

When the distribution is not well summarised by one number, store draws
$x_1,\dots,x_m$ from it. Common summaries are

$$ \bar{x} = \frac{1}{m}\sum_{j=1}^{m} x_j, \qquad
s^2 = \frac{1}{m-1}\sum_{j=1}^{m} (x_j - \bar{x})^2 , $$

which the caller computes; the package does not. The sample list is stored and hashed
as given, in order.

## Interval

An interval $[a,b]$ gives bounds. The coverage level (for example 95 percent) has no field.
Without it the interval cannot be compared between records, so put it in `source_note`.

## No cross-checks

The schema does not check that `value` lies inside `interval`, that `std_dev` agrees with
`samples`, or that the unit string is a recognised unit. See
[Tutorial 3](../tutorials/03_uncertainty.md) for a worked example.

## Classification uncertainty

`Building.structural_class` is a discrete probability distribution over class labels,
$p_k \in [0,1]$ with $\bigl|\sum_k p_k - 1\bigr| \le 10^{-6}$. The tolerance is a numerical
choice and is tagged DEFAULT in [METHODS](../METHODS.md).
