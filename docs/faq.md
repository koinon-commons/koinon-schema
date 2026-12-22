# FAQ

**Does this package compute structural risk?**
No. It defines records and validates them. It computes no hazard, vulnerability or risk
values and issues no verdicts about any building.

**Why does a SYNTHETIC input make the whole assessment SYNTHETIC?**
So that a result can never look more direct than its weakest input. See
[Provenance order](theory/provenance_order.md).

**Is the content hash a signature?**
No. It detects edits that do not also recompute the hash. See
[Tutorial 4](tutorials/04_tamper_evidence.md).

**Why does a record pass the JSON Schema but fail the Python models?**
Some rules cannot be expressed in JSON Schema. See [Schema contract](theory/schema_contract.md).

**Why is `Location.provenance` MEASURED by default?**
It is the model default. Set the tag yourself when coordinates are assumed or approximate.

**Can I store personal data?**
The models hold no personal data fields. `occupancy_count` is a number only. Free-text fields
such as `source_note` and `field_history` are not checked, so do not put personal data in them.

**Are units converted?**
No. The unit is a free-text label stored with the value. The package neither parses nor
converts units.

**Is the timestamp always UTC?**
The default is the current time in UTC. A timestamp you supply is parsed by pydantic and
stored as given; if it has no offset it is stored without one, so supply an explicit offset
such as `Z`.

**Why does the hash change between two runs?**
If you did not pass `timestamp`, each run uses the current time, which is part of the hash.
Pass a fixed timestamp for reproducible hashes.

**Which Python versions are supported?**
3.12 and later. CI runs 3.12.

**Is this package affiliated with a company product?**
No product, account or data is required. All tools run locally and offline.
