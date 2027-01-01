# Keesha Mortgage Vault (KMV) — User & Access Plan (Week 1, Step 2)

This document defines the user roles, required account details, and page-level access rules for **KeeshaMortgageVault**, built on Django's built-in authentication (`django.contrib.auth`) and permission system.

---

## 1. User Roles & Required Information

### A. Guest / Public Visitor (Unauthenticated)
- **Who:** Prospective UK borrowers browsing the website without signing in.
- **Required Account Data:** None.

### B. Customer / Borrower (`User` with `is_staff=False`)
- **Who:** Registered borrowers using personalised tools (consultations, document uploads, application tracking).
- **Django Built-in `User` Fields:**
  - `username` (unique login identifier)
  - `first_name` & `last_name` (full legal name for mortgage advice)
  - `email` (contact, notifications, and password recovery)
  - `password` (stored hashed via Django's `AUTH_PASSWORD_VALIDATORS`)
  - `is_active`, `date_joined`, `last_login`
- **Planned `CustomerProfile` Fields (for `accounts` app in Week 2+):**
  - `user` (`OneToOneField` -> `auth.User`)
  - `phone_number` (UK mobile/telephone contact)
  - `date_of_birth` (age/term eligibility checks)
  - `current_address` & `postcode`
  - `employment_status` (Employed / Self-Employed / Contractor / Retired)
  - `buyer_type` (First-Time Buyer / Remortgage / Buy-to-Let)

### C. Staff / Mortgage Advisor (`User` with `is_staff=True`, `is_superuser=False`)
- **Who:** Authorized KMV brokers/advisors handling client enquiries, consultations, and uploaded documents.
- **Django Auth & Group Setup:**
  - `is_staff = True`
  - Assigned to Django `Group` **`Mortgage Advisors`** with scoped model permissions (`view`, `add`, `change`) across `consultations`, `documents`, `enquiries`, and `mortgages` (without `delete` or user-management permissions unless granted).
- **Staff Info:**
  - Standard `User` fields (`username`, `first_name`, `last_name`, `email`)
  - Optional advisor metadata (e.g., CeMAP qualification reference, advisor role title).

### D. Administrator (`User` with `is_staff=True`, `is_superuser=True`)
- **Who:** Practice principal / system administrator.
- **Access:** Full access to `/admin/` and `/dashboard/`, including user/group permission management and `MortgageService` catalog management.

---

## 2. Page & Feature Access Matrix (All 7 Apps)

| App | Planned Feature / Route | Public (Guest) | Customer (`is_authenticated`) | Staff (`is_staff`) | Admin (`is_superuser`) | Access Rule / Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`public`** | Homepage (`/`), About (`/about/`), Health (`/api/v1/health/`) | Yes | Yes | Yes | Yes | Open to everyone |
| **`accounts`** | Register (`/accounts/register/`), Login (`/accounts/login/`) | Yes | Redirect if logged in | Redirect if logged in | Redirect if logged in | Public auth entry points |
| **`accounts`** | Logout (`/accounts/logout/`), Profile (`/accounts/profile/`) | No | Own profile only | Own profile only | Own profile only | `@login_required` |
| **`mortgages`** | Mortgage Options & Calculator (`/mortgages/`, `/mortgages/calculator/`) | Yes | Yes | Yes | Yes | Open educational & calculator tools |
| **`mortgages`** | Manage Mortgage Products / Rates (via Admin/Dashboard) | No | No | View / Edit | Full | Staff/Admin only |
| **`enquiries`** | Submit Public Enquiry (`/enquiries/`) | Yes | Yes | Yes | Yes | Open form (auto-links `user` if logged in) |
| **`enquiries`** | View / Respond to All Enquiries | No | No | Yes | Yes | Staff/Admin only |
| **`consultations`** | Book Consultation (`/consultations/book/`) | No* | Own bookings | View / Update | Full | `@login_required`; customer sees only own bookings |
| **`documents`** | Upload & View KYC / Income Documents (`/documents/`) | No | Own documents only | Assigned / All client docs | Full | `@login_required` + strict owner-or-staff check |
| **`dashboard`** | Management Dashboard (`/dashboard/`) | No | No | Yes | Yes | Staff/Admin only (`user.is_staff`) |
| **Django Admin** | `/admin/` | No | No | Scoped by Group | Full | Built-in `admin.site` (`is_staff` required) |

*\*Note: Public visitors clicking "Book Consultation" on the homepage will be prompted to sign in or register (`LOGIN_URL`) before confirming a consultation slot, or can submit a general enquiry via `enquiries`.*

---

## 3. Django Built-in Foundation for Implementation (Week 2+)

1. **Authentication Settings (`KeeshaMortgageVault/settings.py`):**
   - `LOGIN_URL = '/accounts/login/'`
   - `LOGIN_REDIRECT_URL = '/'`
   - `LOGOUT_REDIRECT_URL = '/'`
   - Password strength enforced via `AUTH_PASSWORD_VALIDATORS`.
2. **Function-Based & Class-Based View Guards:**
   - **Customer pages:** `@login_required` or `LoginRequiredMixin`.
   - **Owner-only data isolation:** Always filter customer queries by `request.user` (e.g., `Document.objects.filter(customer=request.user)`) or raise `PermissionDenied` (`403`) if another non-staff user requests the object.
   - **Staff management pages:** `@staff_member_required` or `UserPassesTestMixin` (`test_func` checking `self.request.user.is_staff`) combined with `@permission_required` / `PermissionRequiredMixin`.
3. **Protected Media & Document Handling:**
   - Uploaded documents stored under `MEDIA_ROOT` (`media/`) must **not** be linked publicly for unauthenticated users in production; serve client documents through an authenticated Django view that verifies `doc.customer == request.user or request.user.is_staff`.
4. **Role Setup via Django Admin / Management Command:**
   - Create the `Mortgage Advisors` `Group` in `/admin/` and assign app permissions without writing custom role tables from scratch.
