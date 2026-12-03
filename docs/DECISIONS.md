# Decisions

- Used `pydantic` v2 `BaseModel` for `Quantity`, `Building`, and `Assessment` to get strict validation and JSON Schema export without custom boilerplate.
- Used `jsonschema` as a dev dependency so S5 validates exported schemas with an independent library.
