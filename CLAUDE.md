# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 运行代码

```bash
python bubble_sort.py
```

## 代码结构

仓库目前只有一个文件 `bubble_sort.py`，包含：

- `bubble_sort(arr)` — 标准冒泡排序，时间复杂度 O(n²)
- `bubble_sort_optimized(arr)` — 优化版，发现某轮无交换则提前终止
- `test_bubble_sort()` — 内置测试函数，直接在 `__main__` 块中调用
