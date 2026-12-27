#!/usr/bin/env bash
# Builds the read-only test APK. Called in the app folder (my_app) by scripts/build/android.sh.
set -euo pipefail
python3 "$GITHUB_WORKSPACE/coursy/guest_lock.py"
python3 "$GITHUB_WORKSPACE/coursy/software_gpu.py"
git clone --depth 1 -b 3.32.1 https://github.com/flutter/flutter.git "$RUNNER_TEMP/flutter"
export PATH="$RUNNER_TEMP/flutter/bin:$PATH"
flutter pub get
flutter build apk --debug --target-platform android-x64
