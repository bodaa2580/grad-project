Frontend fixes applied:
- Fixed broken Home import by using Home.jsx
- Added routes for Login, Register, Devices, Profile, Games, Tournaments, About
- Replaced axios with native fetch wrapper to avoid missing dependency issues
- Added auth token persistence and automatic Authorization header handling
- Fixed Profile API path to /api/accounts/me/
- Added wallet top-up and session stop actions on Profile page
- Added logout button and conditional navbar links
