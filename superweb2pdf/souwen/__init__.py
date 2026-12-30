"""旧版 SouWen 插件适配层，适用于 SouWen 1.1.0 和 1.1.1。

entry_point 声明在 pyproject.toml:

    [project.entry-points."souwen.plugins"]
    superweb2pdf = "superweb2pdf.souwen.plugin:plugin"
"""

from __future__ import annotations

from superweb2pdf.souwen.plugin import plugin

__all__ = ["plugin"]
