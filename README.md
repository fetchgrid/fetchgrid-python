# fetchgrid (Python SDK & CLI)

Zero-dependency Python client and CLI for [FetchGrid](https://api.fetchgrid.cc/?ref=pypi_readme) & [SocialGrid API](https://socialgridapi.social/?ref=pypi_readme) — 58 real-time Instagram, LinkedIn (Proxycurl replacement), Facebook & Meta Ad Library endpoints.

- **Get Free Instant Key (30s)**: [https://api.fetchgrid.cc/get-api-key?ref=pypi_readme](https://api.fetchgrid.cc/get-api-key?ref=pypi_readme)
- **Prepaid Credit Packs ($10+, Never Expires)**: [https://api.fetchgrid.cc/prepaid?ref=pypi_readme](https://api.fetchgrid.cc/prepaid?ref=pypi_readme)
- **Direct Engineering & Billing Contact**: [social@fetchgrid.cc](mailto:social@fetchgrid.cc) · [api@socialgridapi.social](mailto:api@socialgridapi.social)

```python
from fetchgrid import FetchGridClient

client = FetchGridClient(api_key="YOUR_API_KEY")
print(client.instagram_reels("nike", include_saves=True, include_shares=True))
print(client.linkedin_company("stripe"))
print(client.meta_ads_search("shopify", country="US"))
```

## Support & Volume Top-Ups

- **Email**: [social@fetchgrid.cc](mailto:social@fetchgrid.cc) · [api@socialgridapi.social](mailto:api@socialgridapi.social)
- **Docs**: [https://api.fetchgrid.cc/docs?ref=pypi_readme](https://api.fetchgrid.cc/docs?ref=pypi_readme) · [https://socialgridapi.social/docs/?ref=pypi_readme](https://socialgridapi.social/docs/?ref=pypi_readme)
