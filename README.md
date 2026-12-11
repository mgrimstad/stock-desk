# Stock Desk

Mike's installable stock app: sector moves, a watchlist with charts, and Claude's two paper portfolios (steady and aggressive). Paper money only; no personal holdings.

- Live app: https://mgrimstad.github.io/stock-desk/
- Data: a password-protected Google Apps Script feed ("Stock Desk Feed") that reads the Stock App Feed and paper portfolio sheets. The feed link is pasted into the app once and saved on the phone; it is not stored in this repository.
- Built from the Claude artifact version of Stock Desk by `build.py`, which swaps the Claude connector for the feed.
