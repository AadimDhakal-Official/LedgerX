import os

# Run Qt without a display so UI smoke tests work in CI / headless shells.
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
