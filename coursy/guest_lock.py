"""Test build only: makes the app read-only. Run in the app folder, after checkout.

The testers use the live server, so every request that is not a GET (sign-up, login,
booking, review, favourite, device token...) is refused inside the app before it is sent.
Stops the build if the place to patch is not found: no lock, no test."""
from pathlib import Path

path = Path("lib/core/network/api_client.dart")
source = path.read_text(encoding="utf-8")
anchor = "    setupDioAdapter(dio);\n"
if source.count(anchor) != 1:
    raise SystemExit("guest lock: api_client.dart changed, update coursy/guest_lock.py")
lock = """    dio.interceptors.add(
      InterceptorsWrapper(
        onRequest: (options, handler) => options.method.toUpperCase() == 'GET'
            ? handler.next(options)
            : handler.reject(DioException(requestOptions: options, type: DioExceptionType.connectionError)),
      ),
    );
"""
path.write_text(source.replace(anchor, anchor + lock), encoding="utf-8")
print("guest lock: on")
