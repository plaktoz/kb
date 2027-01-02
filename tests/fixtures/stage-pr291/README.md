# Stage fixture: PR #291 run (2027-01-02 12:05)

Input for testing one pipeline stage in a throwaway clone. Built from commit 0133ea8 (PR #291).

- raw/url/2027-01-02-news-aggregation-10.md: the URL list the scrape stage reads (20 URLs, one was a 404 in that run).
- raw/processed/: the 19 articles that run archived, i.e. the scrape stage's OUTPUT. Use them to check the ingest stage (their input) and as expected output when checking scrape. They are not scrape input.

Stage inputs:
- scrape: raw/url/ (the URL list)
- ingest: raw/ (the scraped article text. The ingest stage reads it from raw/ and moves it to raw/processed/, so copy the 19 files back to raw/ before the ingest stage)
- newsletter: wiki/ and kbm.log.md from the real vault at the same commit (not in this fixture)
