# Gemini ML Reconstruction Demo# Gemini ML Reconstruction Demo-## Features



Small command-line tool that rebuilds fragmented text using Google's Gemini models, enriches the result with contextual web links via SerpAPI, and saves a formatted report.-



## FeaturesSmall command-line tool that rebuilds fragmented text using Google's Gemini models, enriches the result with contextual web links via SerpAPI, and saves a formatted report.- 🤖 **Gemini reconstruction** – Rebuilds degraded text using the Generative Language API.



- 🤖 **Gemini reconstruction** – Rebuilds degraded text using the Generative Language API.- 🔗 **Contextual search** – Pulls supporting sources from Google via SerpAPI.

- 🔗 **Contextual search** – Pulls supporting sources from Google via SerpAPI.

- 📝 **Report output** – Produces a timestamped summary saved to `reconstruction_report.txt`.## Features- 📝 **Report output** – Produces a timestamped summary saved to `reconstruction_report.txt`.

- ✅ **Credential verification** – Fails fast if required secrets or model settings are invalid.

- ✅ **Credential verification** – Fails fast if required secrets or model settings are invalid.

## Quick start

- 🤖 **Gemini reconstruction** – Rebuilds degraded text using the Generative Language API.-

1. Clone or download this repository.

2. (Recommended) Create and activate a Python virtual environment.- 🔗 **Contextual search** – Pulls supporting sources from Google via SerpAPI.-## Quick start

3. Install dependencies:

   ```bash- 📝 **Report output** – Produces a timestamped summary saved to `reconstruction_report.txt`.-

   pip install -r requirements.txt

   ```- ✅ **Credential verification** – Fails fast if required secrets or model settings are invalid.-1. Clone or download this repository.

4. Copy the provided template and set credentials:

   ```bash-2. (Recommended) Create and activate a Python virtual environment.

   cp .env.example .env

   ```## Quick start-3. Install dependencies:

   - `GEMINI_API_KEY` – Google Gemini API key.

   - `SERPAPI_KEY` – SerpAPI key for Google Search results.-   ```bash

   - Optional: `GEMINI_MODEL` – Gemini model identifier. When unset the app attempts to list available models and selects a free-tier option (preferring `models/gemini-2.0-flash`, then `models/gemini-2.5-flash`, etc.). You can provide either the full name (`models/gemini-2.5-flash-lite`) or the short form (`gemini-2.5-flash-lite`).

5. Run the script:1. Clone or download this repository.-   pip install -r requirements.txt

   ```bash

   python main.py2. (Recommended) Create and activate a Python virtual environment.-   ```

   ```

3. Install dependencies:-4. Copy the provided template and set credentials:

At startup you'll see a confirmation similar to `✅ API credentials verified (GEMINI_API_KEY=***abcd, SERPAPI_KEY=***wxyz)`, letting you know both keys were detected. After that, supply the fragmented text when prompted; the script reconstructs it, fetches contextual links, prints a report, and writes `reconstruction_report.txt`.

   ```bash-   ```bash

If you override `GEMINI_MODEL`, the app normalizes the value and raises a clear error if the setting still resembles a placeholder.

   pip install -r requirements.txt-   cp .env.example .env

## Troubleshooting

   ```-   ```

- **Missing or placeholder keys:** The program exits with `Environment validation failed` and lists the offending variables. Populate `.env` with the real secrets, then rerun.

- **Gemini model selection:** Leave `GEMINI_MODEL` unset to let the app auto-detect; it falls back to the free tier `models/gemini-2.0-flash` if the catalog can't be fetched. To force a specific model, set `GEMINI_MODEL` in `.env` (short or full form). The app prefixes missing `models/` automatically.4. Copy the provided template and set credentials:-   - `GEMINI_API_KEY` – Google Gemini API key.

- **SerpAPI quota:** If you hit rate limits or lack access, the request will raise an HTTP error. Check your SerpAPI dashboard for usage details.

   ```bash-   - `SERPAPI_KEY` – SerpAPI key for Google Search results.

## Contributing

   cp .env.example .env-   - Optional: `GEMINI_MODEL` – Gemini model identifier. When unset the app attempts to list available models and selects a free-tier option (preferring `models/gemini-2.0-flash`, then `models/gemini-2.5-flash`, etc.). You can provide either the full name (`models/gemini-2.5-flash-lite`) or the short form (`gemini-2.5-flash-lite`).

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for onboarding steps and expectations.

   ```-5. Run the script:

## License

   - `GEMINI_API_KEY` – Google Gemini API key.-   ```bash

This project is licensed under the [MIT License](LICENSE).

   - `SERPAPI_KEY` – SerpAPI key for Google Search results.-   python main.py

   - Optional: `GEMINI_MODEL` – Gemini model identifier. When unset the app attempts to list available models and selects a free-tier option (preferring `models/gemini-2.0-flash`, then `models/gemini-2.5-flash`, etc.). You can provide either the full name (`models/gemini-2.5-flash-lite`) or the short form (`gemini-2.5-flash-lite`).-   ```

5. Run the script:-

   ```bash-At startup you'll see a confirmation similar to `✅ API credentials verified (GEMINI_API_KEY=***abcd, SERPAPI_KEY=***wxyz)`, letting you know both keys were detected. After that, supply the fragmented text when prompted; the script reconstructs it, fetches contextual links, prints a report, and writes `reconstruction_report.txt`.

   python main.py-

   ```-If you override `GEMINI_MODEL`, the app normalizes the value and raises a clear error if the setting still resembles a placeholder.

-

At startup you'll see a confirmation similar to `✅ API credentials verified (GEMINI_API_KEY=***abcd, SERPAPI_KEY=***wxyz)`, letting you know both keys were detected. After that, supply the fragmented text when prompted; the script reconstructs it, fetches contextual links, prints a report, and writes `reconstruction_report.txt`.-## Troubleshooting

-

If you override `GEMINI_MODEL`, the app normalizes the value and raises a clear error if the setting still resembles a placeholder.- **Missing or placeholder keys:** The program exits with `Environment validation failed` and lists the offending variables. Populate `.env` with the real secrets, then rerun.

- **Gemini model selection:** Leave `GEMINI_MODEL` unset to let the app auto-detect; it falls back to the free tier `models/gemini-2.0-flash` if the catalog can't be fetched. To force a specific model, set `GEMINI_MODEL` in `.env` (short or full form). The app prefixes missing `models/` automatically.

## Troubleshooting- **SerpAPI quota:** If you hit rate limits or lack access, the request will raise an HTTP error. Check your SerpAPI dashboard for usage details.


- **Missing or placeholder keys:** The program exits with `Environment validation failed` and lists the offending variables. Populate `.env` with the real secrets, then rerun.
- **Gemini model selection:** Leave `GEMINI_MODEL` unset to let the app auto-detect; it falls back to the free tier `models/gemini-2.0-flash` if the catalog can't be fetched. To force a specific model, set `GEMINI_MODEL` in `.env` (short or full form). The app prefixes missing `models/` automatically.
- **SerpAPI quota:** If you hit rate limits or lack access, the request will raise an HTTP error. Check your SerpAPI dashboard for usage details.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for onboarding steps and expectations.

## License

This project is licensed under the [MIT License](LICENSE).
