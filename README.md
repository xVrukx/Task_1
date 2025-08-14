# Patient Dashboard & Logout Views (Django)

This small Django module handles:
1. Displaying the **Patient Dashboard** (showing data for the logged-in patient).
2. Handling **User Logout** by clearing session data.

---

## 📂 Files Overview

- **views.py** — Contains two main functions:
  - `pac_dashboard()` → Fetches and displays logged-in patient's info.
  - `logout_view()` → Logs out the current user.

---

✅ Example Flow
User logs in → email saved to session.

User visits /dashboard/ → sees their personal info.

User clicks "Logout" → session is cleared, redirected to login.

Author: Vruk (Yuvraj)
Framework: Django
Database: SQLite3 (or any configured DB)
