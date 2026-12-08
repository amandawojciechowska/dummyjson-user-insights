# Analyze DummyJSON User and Basket Data with Geolocation Enrichment

## User story

As a Python developer, I want to build a project that interacts with the
[DummyJSON API](https://dummyjson.com/), processes user and product data in
batches, enriches user records with geolocation data, and stores the results.
This will make it possible to explore user behavior and location-based trends
using clean, maintainable Python code.

## Acceptance criteria

### Project setup

- Use `uv` to initialize and manage the Python environment.
- Use Ruff for linting and formatting.
- Configure the project with `pyproject.toml`.

### API integration

- Familiarize yourself with the [DummyJSON API](https://dummyjson.com/).
- Retrieve all users using pagination.
- Process each batch before fetching the next one.

### Data extraction

For each user, extract:

- First and last name
- Additional fields such as email and username
- Coordinates (latitude and longitude)

### Geolocation enrichment

- Use each user's coordinates to determine their country.

### Behavioral analysis

- Identify the product category most frequently added to each user's basket.
- For each user batch, fetch each user's carts and resolve product categories
  through the DummyJSON products endpoint. Product categories are cached during
  processing; a failed lookup stops the batch rather than recording a missing
  favorite category.
- Categories are counted once per product entry, as in the existing analysis;
  quantity is not used as a weight.

### Data persistence

- Save the enriched results to a CSV or TXT file.
- Save the same data to a SQLite database with a unique, monotonically
  increasing ID.
- The application saves `users.csv` and `users.db` in
  `src/dummyjson_user_insights/data`, regardless of the working directory.
- Each user batch is saved in one SQLite transaction. Re-running the program
  inserts new rows for the same users.

### Code quality

- Follow PEP 8.
- Maintain a clean, modular project structure.
- Use only the Python standard library (no pandas, NumPy, or similar
  third-party data-processing libraries).
- Include type annotations throughout the codebase.
