# devtool-py-rate-limiter-algorithms — Token Bucket, Sliding Window & Leaky Bucket Rate-Limiter Engine

> Production-ready thread-safe rate limiting primitives (Token Bucket & Sliding Window Log) with Retry-After calculation and X-RateLimit header generation.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Production-ready thread-safe rate limiting primitives (Token Bucket & Sliding Window Log) with Retry-After calculation and X-RateLimit header generation.

**AR (محرك خوارزميات تحديد معدل الطلبات (Token Bucket & Sliding Window)):** مكتبة جاهزة للإنتاج لتحديد معدل استهلاك الواجهات البرمجية API وحمايتها من الضغط الزائد بدقة عالية.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-rate-limiter-algorithms.git
cd devtool-py-rate-limiter-algorithms
python core.py --capacity 10 --rate 2.0
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-rate-limiter-algorithms)
