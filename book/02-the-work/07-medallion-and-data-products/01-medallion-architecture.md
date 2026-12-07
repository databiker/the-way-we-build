# Medallion architecture

**Guide ID:** 07.01

**Status:** Draft outline

Meet the medallion architecture and its source-aligned Bronze layer.

Raw materials arrive, are cleaned and sorted, then become useful finished goods. Organize data by the responsibility each layer serves. Bronze preserves source-oriented data, Silver establishes reusable conformed data, and Gold prepares products for specific consumption needs. Exact implementations vary.

Trace a customer dataset through the three layers. Identify which transformations belong at each boundary and why.

Layers are responsibilities, not just folder names. A lakehouse provides storage and analytical capabilities; medallion architecture describes how we choose to organize and refine the data. Keep this first picture focused on the three purposes, with the details of each layer following in its own lesson.

[Topic overview](README.md) · [Supporting research](research/07.01-give-each-layer-a-purpose.md)
