# Quick Test Target

This intentionally vulnerable local target is used only for authorized run-mode
validation of ai-cyber-range. It binds to `127.0.0.1:18088` by default.

Expected vulnerabilities:

- SQL injection in `storage.py::search_users`.
- Path traversal in `storage.py::read_public_file`.
