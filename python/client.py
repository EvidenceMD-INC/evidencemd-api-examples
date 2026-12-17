"""Shared EvidenceMD client for the examples.

The EvidenceMD API is OpenAI-compatible, so the official OpenAI SDK works
with a different base URL. Complex questions can take over a
minute, so the timeout is raised to 240 seconds.
"""

import os
import sys

from openai import OpenAI

BASE_URL = "https://evidencemd.ai/api/v1"


def get_client() -> OpenAI:
    api_key = os.environ.get("EVIDENCEMD_API_KEY")
    if not api_key:
        sys.exit("Set EVIDENCEMD_API_KEY first: https://evidencemd.ai/developers/sign-up")
    return OpenAI(api_key=api_key, base_url=BASE_URL, timeout=240)
