"""
VK collector removed.

This module previously provided `fetch_vk` to collect posts from the VK API.
The collector has been deprecated and neutralized to remove VK support from
the project while keeping imports safe for other modules that may still
reference `fetch_vk`.

If you want to fully delete this file, remove it from the `collectors/`
directory and remove any remaining imports. For now this stub returns an
empty list and logs a warning so the pipeline runs without VK.
"""
import warnings

def fetch_vk(*args, **kwargs):
    warnings.warn("VK collector has been removed and will return no data.", DeprecationWarning)
    return []
